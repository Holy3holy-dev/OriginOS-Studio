#!/usr/bin/env python3
"""
Автоматический перенос одобренных заявок сообщества из временного буфера Supabase Storage
в безлимитный GitHub Releases + пересборка community_catalog.json + keep-alive Supabase Free.
"""

import hashlib
import http.client
import ipaddress
import json
import os
import re
import socket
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
FORBIDDEN_APK_INNER_EXTS = (".so", ".exe", ".dll", ".sh", ".bat", ".cmd", ".jar")
FORBIDDEN_APK_PERMISSIONS = (
    "android.permission.REQUEST_INSTALL_PACKAGES",
    "android.permission.BIND_ACCESSIBILITY_SERVICE",
    "android.permission.SYSTEM_ALERT_WINDOW",
    "android.permission.WRITE_SECURE_SETTINGS",
    "android.permission.MANAGE_EXTERNAL_STORAGE",
    "android.permission.READ_SMS",
    "android.permission.SEND_SMS",
    "android.permission.RECEIVE_SMS",
    "android.permission.READ_CONTACTS",
    "android.permission.WRITE_CONTACTS",
    "android.permission.READ_CALL_LOG",
    "android.permission.CALL_PHONE",
    "android.permission.RECORD_AUDIO",
    "android.permission.CAMERA",
    "android.permission.ACCESS_FINE_LOCATION",
    "android.permission.ACCESS_BACKGROUND_LOCATION",
    "android.permission.READ_PHONE_STATE",
    "android.permission.BIND_DEVICE_ADMIN",
)
MAX_APK_DEX_BYTES = 16 * 1024 * 1024
CHUNKED_PATH_PREFIX = "chunked:"
MAX_CHUNK_COUNT = 64
MAX_MANIFEST_BYTES = 256 * 1024
MAX_ARCHIVE_BYTES = 500 * 1024 * 1024
MAX_UNCOMPRESSED_BYTES = 2 * 1024 * 1024 * 1024
MAX_EXTERNAL_BYTES = 2 * 1024 * 1024 * 1024
MAX_EXTERNAL_UNCOMPRESSED_BYTES = 4 * 1024 * 1024 * 1024
MAX_ZIP_RATIO = 120.0
ALLOWED_ASSET_EXTS = (".itz", ".mtz", ".zip", ".apk", ".kwgt", ".oswidget", ".ttf", ".otf", ".mp4", ".webp", ".png", ".bin")
CHUNK_BYTES = 1024 * 1024
YANDEX_DISK_HOSTS = ("disk.yandex.ru", "disk.yandex.com", "yadi.sk")
MANAGED_RELEASE_ASSET_RE = re.compile(r"^(?:comm|prev)_([0-9a-fA-F-]{8,})\.[A-Za-z0-9]+$")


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


def find_github_release():
    url = f"https://api.github.com/repos/{GITHUB_REPO}/releases/tags/{RELEASE_TAG}"
    try:
        return http_json(url, headers=gh_headers())
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return None
        raise


def ensure_github_release():
    existing = find_github_release()
    if existing is not None:
        return existing
    create_url = f"https://api.github.com/repos/{GITHUB_REPO}/releases"
    payload = json.dumps({
        "tag_name": RELEASE_TAG,
        "name": "OriginOS Studio Community Assets",
        "body": "Автоматически проверенные и одобренные материалы сообщества OriginOS Studio.",
        "draft": False,
        "prerelease": False,
    }).encode("utf-8")
    return http_json(create_url, method="POST", headers=gh_headers(), body=payload)


def list_release_assets(release_id):
    assets = []
    page = 1
    while True:
        url = f"https://api.github.com/repos/{GITHUB_REPO}/releases/{release_id}/assets?per_page=100&page={page}"
        chunk = http_json(url, headers=gh_headers()) or []
        assets.extend(chunk)
        if len(chunk) < 100:
            break
        page += 1
    return assets


def find_existing_release_asset_url(release_id, filename):
    for asset in list_release_assets(release_id):
        if asset.get("name") == filename and asset.get("browser_download_url"):
            return asset["browser_download_url"]
    return ""


def delete_release_asset(asset_id):
    url = f"https://api.github.com/repos/{GITHUB_REPO}/releases/assets/{asset_id}"
    req = urllib.request.Request(url, headers=gh_headers(), method="DELETE")
    with urllib.request.urlopen(req, timeout=30) as resp:
        resp.read()


def cleanup_orphaned_release_assets(release, active_submission_ids):
    """Удаляет из GitHub Releases ассеты работ, которые сняты с публикации или удалены в Supabase."""
    release_id = (release or {}).get("id")
    if not release_id:
        return 0
    keep = {str(sid).strip().lower() for sid in (active_submission_ids or ()) if sid}
    removed = 0
    for asset in list_release_assets(release_id):
        name = str(asset.get("name") or "")
        match = MANAGED_RELEASE_ASSET_RE.match(name)
        if not match:
            continue
        sub_id = match.group(1).lower()
        if sub_id in keep:
            continue
        asset_id = asset.get("id")
        if not asset_id:
            continue
        try:
            delete_release_asset(asset_id)
            removed += 1
            print(f"Removed orphaned release asset: {name}")
        except Exception as exc:
            print(f"Warn: failed to delete orphaned release asset {name}: {exc}")
    return removed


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


def upload_release_asset_file(release, filename, file_path, content_type="application/octet-stream"):
    """Потоково загружает файл с диска в GitHub Releases без загрузки всего объёма в ОЗУ."""
    file_size = os.path.getsize(file_path)
    if file_size <= 0 or file_size > MAX_EXTERNAL_BYTES:
        raise ValueError(f"Invalid asset file size: {file_size}")
    base = release["upload_url"].split("{")[0]
    url = f"{base}?name={urllib.parse.quote(filename)}"
    parsed = urllib.parse.urlsplit(url)
    path_with_query = parsed.path + (f"?{parsed.query}" if parsed.query else "")

    headers = gh_headers(content_type)
    headers["Content-Length"] = str(file_size)

    conn = http.client.HTTPSConnection(parsed.netloc, timeout=600)
    try:
        conn.putrequest("POST", path_with_query)
        for k, v in headers.items():
            conn.putheader(k, v)
        conn.endheaders()
        with open(file_path, "rb") as fh:
            while True:
                chunk = fh.read(CHUNK_BYTES)
                if not chunk:
                    break
                conn.send(chunk)
        resp = conn.getresponse()
        body = resp.read()
        if resp.status == 422 and release.get("id"):
            existing = find_existing_release_asset_url(release["id"], filename)
            if existing:
                return existing
        if resp.status < 200 or resp.status >= 300:
            err_preview = body.decode("utf-8", errors="replace")[:400]
            raise RuntimeError(f"GitHub asset upload HTTP {resp.status}: {err_preview}")
        res = json.loads(body.decode("utf-8"))
        return res["browser_download_url"]
    finally:
        conn.close()


def _assert_public_host(hostname):
    """Запрещает обращения к локальным/внутренним адресам (защита от SSRF)."""
    if not hostname:
        raise ValueError("Missing URL host")
    low = hostname.lower().rstrip(".")
    if low == "localhost" or low.endswith((".local", ".internal", ".localhost")):
        raise ValueError(f"Forbidden host: {hostname}")
    try:
        infos = socket.getaddrinfo(low, 443, type=socket.SOCK_STREAM)
    except socket.gaierror as exc:
        raise ValueError(f"Cannot resolve host {hostname}: {exc}") from exc
    if not infos:
        raise ValueError(f"Empty DNS answer for {hostname}")
    for info in infos:
        ip_str = info[4][0].split("%")[0]
        ip = ipaddress.ip_address(ip_str)
        if (
            ip.is_private
            or ip.is_loopback
            or ip.is_link_local
            or ip.is_multicast
            or ip.is_reserved
            or ip.is_unspecified
        ):
            raise ValueError(f"Forbidden non-public IP resolved for {hostname}: {ip_str}")


class _SafeHttpsRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Проверяет каждый HTTPS-редирект на отсутствие SSRF и http-даунгрейда."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        next_url = urllib.parse.urljoin(req.full_url, newurl)
        parsed = urllib.parse.urlsplit(next_url)
        if parsed.scheme.lower() != "https" or not parsed.hostname:
            raise ValueError("Redirect to non-HTTPS URL is forbidden")
        _assert_public_host(parsed.hostname)
        return super().redirect_request(req, fp, code, msg, headers, next_url)


def _is_iconpack_kind(kind):
    return (kind or "").strip().lower() == "iconpack"


def _is_widget_kind(kind):
    return (kind or "").strip().lower() == "widget"


def _is_apk_allowed_kind(kind):
    return _is_iconpack_kind(kind) or _is_widget_kind(kind)


def normalize_external_download_url(raw_url, kind=""):
    """Проверяет и преобразует внешнюю HTTPS-ссылку (Google Drive / Dropbox / Яндекс.Диск / прямую) в прямой URL."""
    url = (raw_url or "").strip()
    if not url:
        raise ValueError("Empty external URL")
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme.lower() != "https":
        raise ValueError("Only https:// links are allowed")
    if parsed.username or parsed.password:
        raise ValueError("Credentials in URL are forbidden")
    host = (parsed.hostname or "").lower()
    if not host:
        raise ValueError("Invalid URL host")
    if host == "localhost" or host.endswith((".local", ".internal", ".localhost")):
        raise ValueError(f"Forbidden host: {host}")
    try:
        ip = ipaddress.ip_address(host.strip("[]"))
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_multicast or ip.is_reserved or ip.is_unspecified:
            raise ValueError(f"Forbidden IP host: {host}")
    except ValueError as ip_err:
        if "Forbidden IP host" in str(ip_err):
            raise

    low_path = parsed.path.lower()
    if (low_path.endswith(".apk") or ".apk" in urllib.parse.unquote(low_path)) and not _is_apk_allowed_kind(kind):
        raise ValueError("APK files are only allowed in the iconpack and widget categories")

    # Преобразование ссылок Google Drive в прямую ссылку скачивания
    if host == "drive.google.com":
        m = re.search(r"/file/d/([A-Za-z0-9_-]{10,})", parsed.path)
        file_id = m.group(1) if m else urllib.parse.parse_qs(parsed.query).get("id", [""])[0]
        if file_id:
            return f"https://drive.google.com/uc?export=download&confirm=t&id={urllib.parse.quote(file_id)}"

    # Преобразование ссылок Dropbox в прямую отдачу файла (dl=1)
    if host in ("dropbox.com", "www.dropbox.com"):
        qs = urllib.parse.parse_qs(parsed.query, keep_blank_values=True)
        qs["dl"] = ["1"]
        new_query = urllib.parse.urlencode(qs, doseq=True)
        return urllib.parse.urlunsplit(("https", parsed.netloc, parsed.path, new_query, ""))

    return url


def _pick_ext_from_response(url, content_disp, file_path, kind=""):
    """Определяет безопасное расширение по заголовку ответа, URL или сигнатуре PK."""
    candidates = []
    if content_disp:
        m = re.search(r'filename\*?=(?:UTF-8\'\')?"?([^";]+)"?', content_disp, re.IGNORECASE)
        if m:
            candidates.append(urllib.parse.unquote(m.group(1).strip()))
    candidates.append(urllib.parse.urlsplit(url).path)
    for cand in candidates:
        ext = os.path.splitext(cand)[1].lower()
        if ext == ".apk":
            if _is_apk_allowed_kind(kind):
                return ".apk"
            raise ValueError("APK files are only allowed in the iconpack and widget categories")
        if ext in FORBIDDEN_ARCHIVE_EXTS:
            raise ValueError(f"Forbidden file extension: {ext}")
        if ext in ALLOWED_ASSET_EXTS:
            return ext
    with open(file_path, "rb") as fh:
        head = fh.read(4)
    return ".zip" if head[:2] == b"PK" else ".bin"


def resolve_yandex_disk_download_url(public_url, kind=""):
    """Преобразует публичную ссылку Яндекс.Диска в прямой HTTPS-URL через официальный публичный API."""
    api_url = (
        "https://cloud-api.yandex.net/v1/disk/public/resources/download?public_key="
        + urllib.parse.quote(public_url, safe="")
    )
    data = http_json(api_url, headers={"User-Agent": "OriginStudio-CommunityBot"})
    href = (data or {}).get("href", "").strip()
    if not href:
        raise ValueError("Yandex Disk public link did not return a download href")
    return normalize_external_download_url(href, kind=kind)


def download_external_url_to_file(raw_url, dest_path, max_bytes=MAX_EXTERNAL_BYTES, kind=""):
    """Потоково скачивает внешний ресурс во временный файл на диске и возвращает (size, sha256, ext)."""
    norm_url = normalize_external_download_url(raw_url, kind=kind)
    host = (urllib.parse.urlsplit(norm_url).hostname or "").lower()
    if host in YANDEX_DISK_HOSTS:
        norm_url = resolve_yandex_disk_download_url(norm_url, kind=kind)
        host = (urllib.parse.urlsplit(norm_url).hostname or "").lower()
    _assert_public_host(host)

    opener = urllib.request.build_opener(_SafeHttpsRedirectHandler)
    req = urllib.request.Request(norm_url, headers={"User-Agent": "OriginStudio-CommunityBot"})
    hasher = hashlib.sha256()
    total = 0

    with opener.open(req, timeout=180) as resp:
        final_url = resp.geturl()
        ctype = (resp.headers.get("Content-Type") or "").lower()
        if "text/html" in ctype:
            raise ValueError("External URL returned HTML page instead of a direct downloadable file")
        cl_hdr = resp.headers.get("Content-Length")
        if cl_hdr and cl_hdr.isdigit() and int(cl_hdr) > max_bytes:
            raise ValueError(f"External file exceeds limit: {cl_hdr} bytes")
        content_disp = resp.headers.get("Content-Disposition") or ""

        with open(dest_path, "wb") as out_fh:
            while True:
                chunk = resp.read(CHUNK_BYTES)
                if not chunk:
                    break
                total += len(chunk)
                if total > max_bytes:
                    raise ValueError(f"External file exceeds max size ({max_bytes} bytes)")
                hasher.update(chunk)
                out_fh.write(chunk)

    if total == 0:
        raise ValueError("External file is empty")
    ext = _pick_ext_from_response(final_url, content_disp, dest_path, kind=kind)
    return total, hasher.hexdigest().lower(), ext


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


def download_storage_object_to_stream(storage_path, out_fh, max_bytes, total_hasher=None):
    """Потоково скачивает объект из pending-uploads прямо в файловый поток, возвращая (size, part_sha256)."""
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
    part_hasher = hashlib.sha256()
    part_total = 0
    with urllib.request.urlopen(req, timeout=180) as resp:
        while True:
            chunk = resp.read(CHUNK_BYTES)
            if not chunk:
                break
            part_total += len(chunk)
            if part_total > max_bytes:
                raise ValueError(f"Storage object exceeds limit ({max_bytes} bytes)")
            out_fh.write(chunk)
            part_hasher.update(chunk)
            if total_hasher is not None:
                total_hasher.update(chunk)
    return part_total, part_hasher.hexdigest().lower()


def _validate_manifest_path(manifest_path):
    clean = (manifest_path or "").strip()
    if not clean or clean.startswith("/") or "\\" in clean or ".." in clean or not clean.endswith("/manifest.json"):
        raise ValueError(f"Invalid chunked manifest path: {manifest_path}")
    parent_prefix = clean[:-len("manifest.json")]
    if parent_prefix.count("/") < 2:
        raise ValueError(f"Invalid chunked parent prefix: {parent_prefix}")
    return clean, parent_prefix


def assemble_chunked_storage_to_file(chunked_ref, dest_path, max_bytes=MAX_ARCHIVE_BYTES, kind=""):
    """
    Потоково собирает чанковую загрузку (`chunked:<uid>/<uploadId>/manifest.json`) на диск runner'а,
    проверяя целостность каждого чанка и защиту от path traversal.
    Возвращает (actual_size, actual_sha256, ext, cleanup_paths).
    """
    manifest_raw_path = chunked_ref[len(CHUNKED_PATH_PREFIX):]
    manifest_path, parent_prefix = _validate_manifest_path(manifest_raw_path)

    raw_manifest = download_storage_object(manifest_path)
    if not raw_manifest or len(raw_manifest) > MAX_MANIFEST_BYTES:
        raise ValueError("Invalid or oversized chunked manifest")
    try:
        manifest = json.loads(raw_manifest.decode("utf-8"))
    except Exception as exc:
        raise ValueError(f"Malformed chunked manifest JSON: {exc}") from exc

    parts = manifest.get("parts")
    if not isinstance(parts, list) or not parts or len(parts) > MAX_CHUNK_COUNT:
        raise ValueError("Invalid chunked manifest parts list")

    file_name = str(manifest.get("file_name") or "asset.bin")
    low_name = file_name.lower()
    if low_name.endswith(".apk"):
        if not _is_apk_allowed_kind(kind):
            raise ValueError(f"APK files are only allowed in the iconpack and widget categories: {file_name}")
    elif any(low_name.endswith(bad) for bad in FORBIDDEN_ARCHIVE_EXTS):
        raise ValueError(f"Forbidden file extension in manifest: {file_name}")

    expected_total = int(manifest.get("total_size") or 0)
    if expected_total <= 0 or expected_total > max_bytes:
        raise ValueError(f"Invalid declared total_size in manifest: {expected_total}")

    total_hasher = hashlib.sha256()
    total_written = 0
    cleanup_paths = []

    with open(dest_path, "wb") as out_fh:
        for idx, part in enumerate(parts):
            if not isinstance(part, dict):
                raise ValueError(f"Invalid part descriptor at index {idx}")
            part_path = str(part.get("path") or "").strip()
            if not part_path.startswith(parent_prefix) or ".." in part_path or "\\" in part_path:
                raise ValueError(f"Forbidden chunk path outside upload prefix: {part_path}")
            cleanup_paths.append(part_path)
            remaining = max_bytes - total_written
            if remaining <= 0:
                raise ValueError(f"Chunked upload exceeds max size ({max_bytes} bytes)")
            part_size, part_sha = download_storage_object_to_stream(
                part_path, out_fh, remaining, total_hasher=total_hasher
            )
            decl_size = int(part.get("size") or 0)
            if decl_size > 0 and part_size != decl_size:
                raise ValueError(f"Chunk {idx} size mismatch: expected={decl_size} actual={part_size}")
            decl_sha = str(part.get("sha256") or "").strip().lower()
            if decl_sha and part_sha != decl_sha:
                raise ValueError(f"Chunk {idx} SHA256 mismatch")
            total_written += part_size

    cleanup_paths.append(manifest_path)

    if total_written != expected_total:
        raise ValueError(f"Assembled size mismatch: expected={expected_total} actual={total_written}")

    actual_sha = total_hasher.hexdigest().lower()
    manifest_sha = str(manifest.get("sha256") or "").strip().lower()
    if manifest_sha and actual_sha != manifest_sha:
        raise ValueError(f"Manifest SHA256 mismatch: expected={manifest_sha} actual={actual_sha}")

    ext = os.path.splitext(file_name)[1].lower()
    if ext not in ALLOWED_ASSET_EXTS:
        ext = _pick_ext_from_response("", "", dest_path)
    return total_written, actual_sha, ext, cleanup_paths


def delete_storage_object(storage_path):
    if not storage_path or storage_path.startswith(("http://", "https://")):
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


def delete_storage_ref(storage_ref, known_cleanup_paths=None):
    """Удаляет одиночный объект или всю группу чанков + manifest.json из pending-uploads."""
    if not storage_ref or storage_ref.startswith(("http://", "https://")):
        return
    if known_cleanup_paths:
        for p in known_cleanup_paths:
            delete_storage_object(p)
        return
    if storage_ref.startswith(CHUNKED_PATH_PREFIX):
        try:
            manifest_path, parent_prefix = _validate_manifest_path(storage_ref[len(CHUNKED_PATH_PREFIX):])
            try:
                raw_manifest = download_storage_object(manifest_path)
                manifest = json.loads(raw_manifest.decode("utf-8"))
                for part in manifest.get("parts") or []:
                    part_path = str((part or {}).get("path") or "").strip()
                    if part_path.startswith(parent_prefix) and ".." not in part_path:
                        delete_storage_object(part_path)
            except Exception as exc:
                print(f"Warn: could not expand chunked manifest {manifest_path} during cleanup: {exc}")
            delete_storage_object(manifest_path)
        except Exception as exc:
            print(f"Warn: invalid chunked ref during cleanup {storage_ref}: {exc}")
        return
    delete_storage_object(storage_ref)


def _extract_ascii_from_utf16le(raw_bytes, start_offset):
    out = []
    n = len(raw_bytes)
    i = start_offset
    while i + 1 < n:
        lo = raw_bytes[i]
        hi = raw_bytes[i + 1]
        if hi == 0 and 0x20 <= lo <= 0x7E:
            out.append(chr(lo))
        else:
            out.append(" ")
        i += 2
    return "".join(out)


def validate_apk_icon_pack_file(file_path, max_uncompressed=MAX_UNCOMPRESSED_BYTES):
    """Проверяет, что APK является безопасным иконпаком (appfilter/drawable, 0 .so, без опасных прав)."""
    size = os.path.getsize(file_path)
    has_manifest = False
    has_iconpack_marker = False
    dex_total = 0
    total_uncomp = 0
    manifest_bytes = b""

    with zipfile.ZipFile(file_path, "r") as zf:
        for info in zf.infolist():
            low = info.filename.lower()
            if ".." in low or low.endswith(FORBIDDEN_APK_INNER_EXTS):
                raise ValueError(f"Unsafe APK icon pack entry: {info.filename}")
            total_uncomp += info.file_size
            if low == "androidmanifest.xml":
                has_manifest = True
                if info.file_size > 2 * 1024 * 1024:
                    raise ValueError("Invalid APK icon pack: AndroidManifest.xml too large")
                manifest_bytes = zf.read(info)
            elif low.endswith(".dex"):
                dex_total += info.file_size
                if dex_total > MAX_APK_DEX_BYTES:
                    raise ValueError(f"Unsafe APK icon pack: classes.dex exceeds {MAX_APK_DEX_BYTES} bytes")
            elif (
                low == "appfilter.xml"
                or low.endswith(("/appfilter.xml", "/drawable.xml", "/icon_pack.xml", "/theme_resources.xml", "/iconpack.xml"))
            ):
                has_iconpack_marker = True

    if total_uncomp > max_uncompressed:
        raise ValueError(f"Zip-bomb protection triggered: {total_uncomp} bytes")
    if size > 0 and (total_uncomp / float(size)) > MAX_ZIP_RATIO:
        raise ValueError("Zip compression ratio exceeded")
    if not has_manifest or len(manifest_bytes) < 16:
        raise ValueError("Invalid APK icon pack: missing AndroidManifest.xml")
    if not has_iconpack_marker:
        raise ValueError("Invalid APK icon pack: missing appfilter.xml / drawable.xml")

    utf8_view = manifest_bytes.decode("latin-1", errors="ignore")
    utf16_even = _extract_ascii_from_utf16le(manifest_bytes, 0)
    utf16_odd = _extract_ascii_from_utf16le(manifest_bytes, 1)
    for perm in FORBIDDEN_APK_PERMISSIONS:
        if perm in utf8_view or perm in utf16_even or perm in utf16_odd:
            raise ValueError(f"Unsafe APK icon pack: forbidden permission {perm}")


def validate_apk_widget_file(file_path, max_uncompressed=MAX_UNCOMPRESSED_BYTES):
    """Проверяет, что APK является безопасным виджетом (APPWIDGET_UPDATE/appwidget, 0 .so, без опасных прав)."""
    size = os.path.getsize(file_path)
    has_manifest = False
    has_xml_meta = False
    dex_total = 0
    total_uncomp = 0
    manifest_bytes = b""

    with zipfile.ZipFile(file_path, "r") as zf:
        for info in zf.infolist():
            low = info.filename.lower()
            if ".." in low or low.endswith(FORBIDDEN_APK_INNER_EXTS):
                raise ValueError(f"Unsafe APK widget entry: {info.filename}")
            total_uncomp += info.file_size
            if low == "androidmanifest.xml":
                has_manifest = True
                if info.file_size > 2 * 1024 * 1024:
                    raise ValueError("Invalid APK widget: AndroidManifest.xml too large")
                manifest_bytes = zf.read(info)
            elif low.endswith(".dex"):
                dex_total += info.file_size
                if dex_total > MAX_APK_DEX_BYTES:
                    raise ValueError(f"Unsafe APK widget: classes.dex exceeds {MAX_APK_DEX_BYTES} bytes")
            elif low.startswith("res/xml") and low.endswith(".xml"):
                has_xml_meta = True

    if total_uncomp > max_uncompressed:
        raise ValueError(f"Zip-bomb protection triggered: {total_uncomp} bytes")
    if size > 0 and (total_uncomp / float(size)) > MAX_ZIP_RATIO:
        raise ValueError("Zip compression ratio exceeded")
    if not has_manifest or len(manifest_bytes) < 16:
        raise ValueError("Invalid APK widget: missing AndroidManifest.xml")

    utf8_view = manifest_bytes.decode("latin-1", errors="ignore")
    utf16_even = _extract_ascii_from_utf16le(manifest_bytes, 0)
    utf16_odd = _extract_ascii_from_utf16le(manifest_bytes, 1)
    has_widget_action = (
        "APPWIDGET_UPDATE" in utf8_view
        or "APPWIDGET_UPDATE" in utf16_even
        or "APPWIDGET_UPDATE" in utf16_odd
        or "android.appwidget.provider" in utf8_view
        or "android.appwidget.provider" in utf16_even
        or "android.appwidget.provider" in utf16_odd
    )
    if not (has_widget_action or has_xml_meta):
        raise ValueError("Invalid APK widget: missing APPWIDGET_UPDATE / android.appwidget.provider")

    for perm in FORBIDDEN_APK_PERMISSIONS:
        if perm in utf8_view or perm in utf16_even or perm in utf16_odd:
            raise ValueError(f"Unsafe APK widget: forbidden permission {perm}")


def validate_payload_file(
    file_path,
    expected_sha256="",
    max_bytes=MAX_ARCHIVE_BYTES,
    max_uncompressed=MAX_UNCOMPRESSED_BYTES,
    kind="",
    ext="",
):
    """Проверяет файл на диске: размер, SHA-256 и безопасность архива или APK-иконпака/виджета."""
    size = os.path.getsize(file_path)
    if size == 0 or size > max_bytes:
        raise ValueError(f"Invalid size: {size}")

    hasher = hashlib.sha256()
    with open(file_path, "rb") as fh:
        head = fh.read(2)
        if head:
            hasher.update(head)
        while True:
            chunk = fh.read(CHUNK_BYTES)
            if not chunk:
                break
            hasher.update(chunk)
    actual_sha = hasher.hexdigest().lower()
    if expected_sha256 and actual_sha != expected_sha256.lower():
        raise ValueError(f"SHA256 mismatch: expected={expected_sha256} actual={actual_sha}")

    if (ext or "").lower() == ".apk":
        if not _is_apk_allowed_kind(kind):
            raise ValueError("APK files are only allowed in the iconpack and widget categories")
        if head != b"PK":
            raise ValueError("Invalid APK file signature")
        if _is_widget_kind(kind):
            validate_apk_widget_file(file_path, max_uncompressed=max_uncompressed)
        else:
            validate_apk_icon_pack_file(file_path, max_uncompressed=max_uncompressed)
        return actual_sha, size

    if head == b"PK":
        with zipfile.ZipFile(file_path, "r") as zf:
            total_uncomp = 0
            for info in zf.infolist():
                low = info.filename.lower()
                if low.endswith(FORBIDDEN_ARCHIVE_EXTS) or ".." in low:
                    raise ValueError(f"Forbidden entry inside archive: {info.filename}")
                total_uncomp += info.file_size
            if total_uncomp > max_uncompressed:
                raise ValueError(f"Zip-bomb protection triggered: {total_uncomp} bytes")
            if size > 0 and (total_uncomp / float(size)) > MAX_ZIP_RATIO:
                raise ValueError("Zip compression ratio exceeded")
    return actual_sha, size


def validate_payload(data, expected_sha256):
    if not data:
        raise ValueError("Invalid size: 0")
    with tempfile.NamedTemporaryFile(suffix=".bin", delete=False) as tf:
        tf.write(data)
        tmp_path = tf.name
    try:
        validate_payload_file(tmp_path, expected_sha256)
    finally:
        if os.path.exists(tmp_path):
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
        delete_storage_ref(t_path)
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
        sub_kind = (item.get("kind") or "theme").strip().lower()
        is_external_link = temp_path.lower().startswith("https://")
        is_chunked_upload = temp_path.startswith(CHUNKED_PATH_PREFIX)
        tmp_work_path = ""
        cleanup_paths = None
        try:
            fd, tmp_work_path = tempfile.mkstemp(prefix=f"comm_{sub_id}_", suffix=".tmp")
            os.close(fd)
            if is_external_link:
                actual_size, actual_sha, ext = download_external_url_to_file(
                    temp_path, tmp_work_path, MAX_EXTERNAL_BYTES, kind=sub_kind
                )
                validate_payload_file(
                    tmp_work_path,
                    expected_sha256="",
                    max_bytes=MAX_EXTERNAL_BYTES,
                    max_uncompressed=MAX_EXTERNAL_UNCOMPRESSED_BYTES,
                    kind=sub_kind,
                    ext=ext,
                )
            elif is_chunked_upload:
                actual_size, actual_sha, ext, cleanup_paths = assemble_chunked_storage_to_file(
                    temp_path, tmp_work_path, MAX_ARCHIVE_BYTES, kind=sub_kind
                )
                validate_payload_file(
                    tmp_work_path,
                    expected_sha256=item.get("sha256", ""),
                    max_bytes=MAX_ARCHIVE_BYTES,
                    max_uncompressed=MAX_UNCOMPRESSED_BYTES,
                    kind=sub_kind,
                    ext=ext,
                )
            else:
                ext = os.path.splitext(temp_path)[1].lower() or ".bin"
                if ext == ".apk":
                    if not _is_apk_allowed_kind(sub_kind):
                        raise ValueError("APK files are only allowed in the iconpack and widget categories")
                elif ext in FORBIDDEN_ARCHIVE_EXTS:
                    raise ValueError(f"Forbidden file extension: {ext}")
                with open(tmp_work_path, "wb") as out_fh:
                    actual_size, actual_sha = download_storage_object_to_stream(
                        temp_path, out_fh, MAX_ARCHIVE_BYTES
                    )
                validate_payload_file(
                    tmp_work_path,
                    expected_sha256=item.get("sha256", ""),
                    max_bytes=MAX_ARCHIVE_BYTES,
                    max_uncompressed=MAX_UNCOMPRESSED_BYTES,
                    kind=sub_kind,
                    ext=ext,
                )

            asset_name = f"comm_{sub_id}{ext}"
            rel_url = upload_release_asset_file(release, asset_name, tmp_work_path)

            prev_url = item.get("preview_url", "")
            prev_temp = item.get("preview_temp_path", "")
            if prev_temp and not prev_url:
                prev_raw = download_storage_object(prev_temp)
                if 32 < len(prev_raw) <= 2 * 1024 * 1024:
                    prev_ext = os.path.splitext(prev_temp)[1].lower() or ".webp"
                    prev_url = upload_release_asset(
                        release, f"prev_{sub_id}{prev_ext}", prev_raw, "image/webp"
                    )

            final_preview_url = prev_url
            patch_fields = {
                "release_url": rel_url,
                "preview_url": final_preview_url,
                "storage_temp_path": "",
            }
            if not prev_temp or final_preview_url:
                patch_fields["preview_temp_path"] = ""
            if is_external_link or is_chunked_upload:
                patch_fields["sha256"] = actual_sha
                patch_fields["size_bytes"] = actual_size
                item["sha256"] = actual_sha
                item["size_bytes"] = actual_size

            patch_submission(sub_id, patch_fields)
            delete_storage_ref(temp_path, cleanup_paths)
            if prev_temp and final_preview_url:
                delete_storage_object(prev_temp)
            item["release_url"] = rel_url
            item["preview_url"] = final_preview_url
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
                delete_storage_ref(temp_path, cleanup_paths)
                delete_storage_object(item.get("preview_temp_path", ""))
            except Exception as cleanup_exc:
                print(f"Warn: failed to reject/cleanup {sub_id}: {cleanup_exc}")
            item["status"] = "rejected"
        except Exception as exc:
            print(f"Warn: transient error publishing {sub_id} (will retry next run): {exc}")
        finally:
            if tmp_work_path and os.path.exists(tmp_work_path):
                os.unlink(tmp_work_path)

    try:
        cleanup_rejected_storage()
    except Exception as exc:
        print(f"Warn: rejected storage cleanup failed: {exc}")

    # Удаляем из GitHub Releases файлы работ, которые были сняты с публикации или удалены в Supabase
    if GITHUB_TOKEN:
        try:
            active_ids = {
                str(x["id"]).lower()
                for x in approved
                if x.get("status") == "approved" and x.get("id")
            }
            rel_for_cleanup = release if release is not None else find_github_release()
            if rel_for_cleanup is not None:
                removed_cnt = cleanup_orphaned_release_assets(rel_for_cleanup, active_ids)
                if removed_cnt:
                    print(f"Cleaned up {removed_cnt} orphaned GitHub release assets.")
        except Exception as exc:
            print(f"Warn: orphaned release assets cleanup failed: {exc}")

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
