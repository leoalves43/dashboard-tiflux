# HANDOFF (2026-12-16)
DONE (branch vercel-services): Vercel services config (`vercel.json`, no bindings), `APP_TIMEZONE`, exports sent chunked; 70 tests green. VPS deploy unchanged (git pull && docker compose up -d --build).
NEXT: `sync` stays on the VPS (decided). User still to confirm names/paths/bindings and access protection. Then `vercel dev` / preview deploy, check functions run in gru1, test a full XLSX export. LATER: store descriptions + communications + attachments (redo 003).
RISKS: `sync` must keep running on the VPS. Dashboard has no auth. Vercel would reach Postgres over the internet without SSL; functions pinned to gru1 (unverified until deploy). Export is bounded by function duration/memory. Table `ticket_descriptions` unused. Modal/hover need Tiflux up. Pre-existing ruff RUF100 in tests/test_exporters.py:32.
CONTEXT: vercel.json, docs/decisions/LOG.md (2026-12-16).
