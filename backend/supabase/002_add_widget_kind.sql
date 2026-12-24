-- =============================================================================
-- OriginOS Studio — Миграция 002: добавление категории «Виджеты» (widget)
-- Позволяет пользователям публиковать стеклянные виджеты (.oswidget, .kwgt, безопасные .apk)
-- Выполните в Supabase Dashboard -> SQL Editor -> Run.
-- =============================================================================

alter table public.submissions drop constraint if exists submissions_kind_check;
alter table public.submissions add constraint submissions_kind_check
    check (kind in ('theme', 'iconpack', 'charge', 'aod', 'kwgt', 'widget', 'wallpaper', 'font'));
