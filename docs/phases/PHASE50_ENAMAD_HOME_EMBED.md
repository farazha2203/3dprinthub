# Phase50 — Enamad trust seal on Home
Date: 2026-12-12
Status: PRODUCTION_VERIFIED

## Requested delta
Place the owner-provided Enamad HTML unchanged on the public homepage so visitors can open the official trust record by clicking its official remotely served logo.

## Touched surfaces
- `templates/website/index.html`: include the Home-only badge partial below the shared footer.
- `templates/website/partials/enamad_seal.html`: preserve the supplied anchor and image markup verbatim, including the empty alt, source URL, referrer policy, code and inline cursor style.
- `scripts/host/phase50_enamad_home_deploy.sh`: exact-baseline, quota-aware, no-database deploy and rollback.

## Must not touch
Other public pages, the shared footer, SEO metadata/schema, site settings, admin, Catalog, products, orders, database/migrations, media/static assets, secrets, or Instagram.

## Safety and verification
- Host base is the clean Production SHA recorded in the runner. Promote only the exact GitHub release tip over the dedicated 3DPrintHub tunnel.
- Back up the prior homepage template and record the absence of the new partial before fast-forward. Keep a checksummed rollback script.
- No database, migration, media, static collection, or environment mutation.
- Require the real cPanel account quota check plus a bounded reserve probe; do not prune unrelated backups to bypass quota.
- Validate rendered Home HTTP 200 and exact official markup after restart.

## Implementation
A separate Home partial contains the exact HTML supplied by the owner. It is included only by the homepage template, directly below the existing footer.

## Verification
- Requested code literal and placement reviewed against the provided snippet.
- Bash syntax and fail-closed invalid-SHA check pass. Exact source/render snippet comparison and Home-template compilation pass. Django system check passes with existing Google-membership and CKEditor warnings.
- A direct Windows request to the Enamad logo endpoint received HTTP 403. The supplied official URL is unchanged; final logo rendering must be checked from the live page/browser, noting the Enamad notice allows up to 24 hours for display.
- GitHub release / Host runtime SHA: `ffacd85efb97a056d5065207e02b9afaf02b0c25` (PR #78 merged).
- The dedicated Host runner passed after a fresh quota check (1979/2000 MiB; bounded 4 MiB reserve probe passed). It retained rollback at `/home/sfkilvrs/3dprinthub-deploy-backups/20261212-194758-phase50-enamad-home` (26,949 bytes); no DB/media/static writes.
- Live Home returned HTTP 200 (68,455 HTML bytes) and contained the exact official logo URL, verification code, and anchor. Production `manage.py check` passed with pre-existing CKEditor4 and in-memory realtime warnings.
- The logo endpoint returned HTTP 403 to a direct request without the site referrer. The exact official markup is in the live HTML; visible logo rendering may take up to 24 hours per Enamad's supplied notice. Browser pixel-level rendering is not independently verified.
- Deployment and live HTML verification are complete; visual logo verification is the only follow-up, after Enamad's propagation window.
