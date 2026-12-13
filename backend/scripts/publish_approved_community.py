#!/usr/bin/env python3
"""
Автоматический перенос одобренных заявок сообщества из временного буфера Supabase Storage
в безлимитный GitHub Releases + пересборка community_catalog.json + keep-alive Supabase Free.
"""

import hashlib
import json
import os
import tempfile
import urllib.error
import urllib.parse
import urllib.request
import zipfile

SUPABASE_URL = os.environ.get("SUPABASE_URL", "").rstrip("/")
SERVICE_KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "")
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")
GITHUB_REPO = os.environ.get("GITHUB_REPOSITORY", "Holy3holy-dev/OriginOS-Studio")
RELEASE_TAG = os.environ.get("RELEASE_TAG", "community-assets-v1")

FORBIDDEN_ARCHIVE_EXTS = (".apk", ".dex", ".so", ".exe", ".dll", ".sh", ".bat", ".cmd", ".jar")
MAX_ARCHIVE_BYTES = 25 * 1024 * 1024
MAX_UNCOMPRESSED_BYTES = 160 * 1024 * 1024
MAX_ZIP_RATIO = 120.0


def http_json(url, method="GET", headers=None, body=None):
    req = urllib.request.Request(url, data=body, headers=headers or {}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            raw = resp.read()
            return json.loads(raw.decode("utf-8")) if raw else None
    except urllib.error.HTTPError as exc:
        if exc.code not in (404, 422):
            try:
                err_body = exc.read().decode("utf-8", errors="replace")[:400]
            except Exception:
                err_body = ""
            print(f"HTTP {exc.code} on {method} {url}: {err_body}")
        raise


def sb_headers(extra=None):
    h = {
        "apikey": SERVICE_KEY,
        "Authorization": f"Bearer {SERVICE_KEY}",
        "Content-Type": "application/json",
        "User-Agent": "OriginStudio-CommunityBot",
    }
    if extra:
        h.update(extra)
    return h


def gh_headers(content_type="application/json"):
    return {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Accept": "application/vnd.github+json",
        "Content-Type": content_type,
        "User-Agent": "OriginStudio-CommunityBot",
    }


def ensure_github_release():
    url = f"https://api.github.com/repos/{GITHUB_REPO}/releases/tags/{RELEASE_TAG}"
    try:
        return http_json(url, headers=gh_headers())
    except urllib.error.HTTPError as exc:
        if exc.code != 404:
            raise
    create_url = f"https://api.github.com/repos/{GITHUB_REPO}/releases"
    payload = json.dumps({
        "tag_name": RELEASE_TAG,
        "name": "OriginOS Studio Community Assets",
        "body": "Автоматически проверенные и одобренные материалы сообщества OriginOS Studio.",
        "draft": False,
        "prerelease": False,
    }).encode("utf-8")
    return http_json(create_url, method="POST", headers=gh_headers(), body=payload)


def find_existing_release_asset_url(release_id, filename):
    url = f"https://api.github.com/repos/{GITHUB_REPO}/releases/{release_id}/assets?per_page=100"
    assets = http_json(url, headers=gh_headers()) or []
    for asset in assets:
        if asset.get("name") == filename and asset.get("browser_download_url"):
            return asset["browser_download_url"]
    return ""


def upload_release_asset(release, filename, data, content_type="application/octet-stream"):
    base = release["upload_url"].split("{")[0]
    url = f"{base}?name={urllib.parse.quote(filename)}"
    try:
        res = http_json(url, method="POST", headers=gh_headers(content_type), body=data)
        return res["browser_download_url"]
    except urllib.error.HTTPError as exc:
        if exc.code == 422 and release.get("id"):
            existing = find_existing_release_asset_url(release["id"], filename)
            if existing:
                return existing
        raise


def download_storage_object(storage_path):
    enc = urllib.parse.quote(storage_path.lstrip("/"), safe="/")
    url = f"{SUPABASE_URL}/storage/v1/object/pending-uploads/{enc}"
    req = urllib.request.Request(
        url,
        headers={
            "apikey": SERVICE_KEY,
            "Authorization": f"Bearer {SERVICE_KEY}",
            "User-Agent": "OriginStudio-CommunityBot",
        },
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        return resp.read()


def delete_storage_object(storage_path):
    if not storage_path:
        return
    enc = urllib.parse.quote(storage_path.lstrip("/"), safe="/")
    url = f"{SUPABASE_URL}/storage/v1/object/pending-uploads/{enc}"
    req = urllib.request.Request(
        url,
        headers={
            "apikey": SERVICE_KEY,
            "Authorization": f"Bearer {SERVICE_KEY}",
            "User-Agent": "OriginStudio-CommunityBot",
        },
        method="DELETE",
    )
    try:
        urllib.request.urlopen(req, timeout=30).read()
    except Exception as exc:
        print(f"Warn: failed to cleanup {storage_path}: {exc}")


def validate_payload(data, expected_sha256):
    if len(data) == 0 or len(data) > MAX_ARCHIVE_BYTES:
        raise ValueError(f"Invalid size: {len(data)}")
    actual_sha = hashlib.sha256(data).hexdigest().lower()
    if expected_sha256 and actual_sha != expected_sha256.lower():
        raise ValueError(f"SHA256 mismatch: expected={expected_sha256} actual={actual_sha}")

    if data[:2] == b"PK":
        with tempfile.NamedTemporaryFile(suffix=".zip", delete=False) as tf:
            tf.write(data)
            tmp_path = tf.name
        try:
            with zipfile.ZipFile(tmp_path, "r") as zf:
                total_uncomp = 0
                for info in zf.infolist():
                    low = info.filename.lower()
                    if low.endswith(FORBIDDEN_ARCHIVE_EXTS) or ".." in low:
                        raise ValueError(f"Forbidden entry inside archive: {info.filename}")
                    total_uncomp += info.file_size
                if total_uncomp > MAX_UNCOMPRESSED_BYTES:
                    raise ValueError(f"Zip-bomb protection triggered: {total_uncomp} bytes")
                if len(data) > 0 and (total_uncomp / float(len(data))) > MAX_ZIP_RATIO:
                    raise ValueError("Zip compression ratio exceeded")
        finally:
            os.unlink(tmp_path)


def patch_submission(sub_id, fields):
    url = f"{SUPABASE_URL}/rest/v1/submissions?id=eq.{urllib.parse.quote(sub_id)}"
    http_json(url, method="PATCH", headers=sb_headers({"Prefer": "return=minimal"}),
              body=json.dumps(fields).encode("utf-8"))


def fetch_all_rows(base_query):
    rows = []
    offset = 0
    page_size = 500
    while True:
        sep = "&" if "?" in base_query else "?"
        url = f"{base_query}{sep}limit={page_size}&offset={offset}"
        chunk = http_json(url, headers=sb_headers()) or []
        rows.extend(chunk)
        if len(chunk) < page_size:
            break
        offset += page_size
    return rows


def cleanup_rejected_storage():
    query = (
        f"{SUPABASE_URL}/rest/v1/submissions"
        "?status=eq.rejected&or=(storage_temp_path.neq.,preview_temp_path.neq.)&limit=200"
    )
    rejected = http_json(query, headers=sb_headers()) or []
    for item in rejected:
        sub_id = item.get("id", "")
        t_path = item.get("storage_temp_path", "")
        p_path = item.get("preview_temp_path", "")
        delete_storage_object(t_path)
        delete_storage_object(p_path)
        if sub_id:
            try:
                patch_submission(sub_id, {"storage_temp_path": "", "preview_temp_path": ""})
            except Exception as exc:
                print(f"Warn: failed to clear rejected temp paths for {sub_id}: {exc}")


def main():
    if not SUPABASE_URL or not SERVICE_KEY:
        print("SUPABASE_URL or SUPABASE_SERVICE_ROLE_KEY not configured; exiting cleanly.")
        return

    # 1. Keep-alive + выборка всех одобренных работ с пагинацией
    approved = fetch_all_rows(
        f"{SUPABASE_URL}/rest/v1/submissions?status=eq.approved&order=created_at.desc"
    )
    print(f"Keep-alive OK. Approved submissions: {len(approved)}")

    release = None
    for item in approved:
        if item.get("release_url"):
            continue
        temp_path = item.get("storage_temp_path", "")
        if not temp_path:
            continue
        if release is None:
            release = ensure_github_release()
        sub_id = item["id"]
        ext = os.path.splitext(temp_path)[1].lower() or ".bin"
        try:
            raw = download_storage_object(temp_path)
            validate_payload(raw, item.get("sha256", ""))
            asset_name = f"comm_{sub_id}{ext}"
            rel_url = upload_release_asset(release, asset_name, raw)

            prev_url = item.get("preview_url", "")
            prev_temp = item.get("preview_temp_path", "")
            if prev_temp and not prev_url:
                prev_raw = download_storage_object(prev_temp)
                if 32 < len(prev_raw) <= 200 * 1024:
                    prev_ext = os.path.splitext(prev_temp)[1].lower() or ".webp"
                    prev_url = upload_release_asset(
                        release, f"prev_{sub_id}{prev_ext}", prev_raw, "image/webp"
                    )

            patch_submission(sub_id, {
                "release_url": rel_url,
                "preview_url": prev_url,
                "storage_temp_path": "",
                "preview_temp_path": "",
            })
            delete_storage_object(temp_path)
            delete_storage_object(prev_temp)
            item["release_url"] = rel_url
            item["preview_url"] = prev_url
            print(f"Published {sub_id} -> {rel_url}")
        except ValueError as exc:
            print(f"Rejected {sub_id} during validation: {exc}")
            try:
                patch_submission(sub_id, {
                    "status": "rejected",
                    "reject_reason": f"Auto-validation failed: {exc}",
                    "storage_temp_path": "",
                    "preview_temp_path": "",
                })
                delete_storage_object(temp_path)
                delete_storage_object(item.get("preview_temp_path", ""))
            except Exception as cleanup_exc:
                print(f"Warn: failed to reject/cleanup {sub_id}: {cleanup_exc}")
            item["status"] = "rejected"
        except Exception as exc:
            print(f"Warn: transient error publishing {sub_id} (will retry next run): {exc}")

    try:
        cleanup_rejected_storage()
    except Exception as exc:
        print(f"Warn: rejected storage cleanup failed: {exc}")

    # 2. Сборка статического community_catalog.json (раздаётся с GitHub + jsDelivr, 0 egress для Supabase)
    published = [
        {
            "id": x["id"],
            "author_id": x.get("author_id", ""),
            "author_name": x.get("author_name", "OriginUser"),
            "kind": x.get("kind", "theme"),
            "title": x.get("title", ""),
            "description": x.get("description", ""),
            "tags": x.get("tags") or [],
            "region_scope": x.get("region_scope", "all"),
            "release_url": x.get("release_url", ""),
            "preview_url": x.get("preview_url", ""),
            "sha256": x.get("sha256", ""),
            "size_bytes": x.get("size_bytes", 0),
            "likes_count": x.get("likes_count", 0),
            "comments_count": x.get("comments_count", 0),
            "created_at": x.get("created_at", ""),
        }
        for x in approved
        if x.get("status") == "approved" and x.get("release_url")
    ]
    out_doc = {
        "schema_version": 1,
        "items": published,
    }
    with open("community_catalog.json", "w", encoding="utf-8") as f:
        json.dump(out_doc, f, ensure_ascii=False, indent=2)
    print(f"Wrote community_catalog.json with {len(published)} items.")


if __name__ == "__main__":
    main()
