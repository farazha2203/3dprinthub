## 2026-12-08 — Phase50.A2U customer journey polish
- Isolated worktree: `C:\Users\Emad-PC\.codex\worktrees\order-customer-polish\3DPrintHub`, branch `codex/order-customer-polish-release-20261208`.
- Host runtime baseline verified through the 3DPrintHub-only router: `/home/sfkilvrs/3dprinthub`, `release/phase50-a2j-hero-20260915`, SHA `6f2ec56d876889279a6a60f3abec2b2d0b4f8d15`.
- No-migration release runner: `scripts/host/phase50_a2u_customer_journey_polish_deploy.sh`; target `release/phase50-a2u-order-journey-base-20261207`; do not run before tests, push and CI pass.

## 2026-10-13 Phase50.A2Z public contact release
- Isolated worktree: `D:\projects\3DPrintHub-contact-current`.
- Candidate branch: `codex/site-contact-social-current`; release target `release/phase50-a2w-service-seo-20261010`.
- Current GitHub release base: `9a546de40fa3bce0d13dc50b06fc21f2b551741f`.
- Verified Host base: `f9d7968d0e157326bff3c060cfa67230432b91ac` on Host branch `release/phase50-a2j-hero-20260915`.
- Guarded runner: `scripts/host/phase50_a2w_service_seo_deploy.sh`; public smoke `scripts/seo/phase50_a2w_service_seo_smoke.py --social`.
- Canonical dirty workspace remains `D:\projects\3DPrintHub`; do not stage its unrelated WIP.
- A2Z Production runtime SHA `d196edc6a3dffc54add147a9d4b4c7cf49b62895`; verified full rollback root `/home/sfkilvrs/3dprinthub-deploy-backups/20261013-162447-phase50-a2w-service-seo`.

## 2026-09-19 verified current Production media paths
- Production root: `/home/sfkilvrs/3dprinthub`.
- Effective Django `MEDIA_ROOT` (verified from live settings): `/home/sfkilvrs/3dprinthub/media`.
- Public canonical Product media storage namespace: `p/<desktop-product-id>/<sha12>/<seo-basename>`, exposed as `/media/p/...` only through the restricted public-media route.
- Static root remains `/home/sfkilvrs/public_html/static`.
- Private media remains `/home/sfkilvrs/3dprinthub/private_media`.
- Older references to `/home/sfkilvrs/public_html/media` are historical/default documentation and are not the effective current runtime setting.

## 2026-10-10 A2X/A2Y service SEO release
- Release worktree: `D:\projects\.worktrees\3dprinthub\isfahan-seo-release-20261010`.
- GitHub release branch: `release/phase50-a2w-service-seo-20261010`; deployed runtime SHA: `f9d7968d0e157326bff3c060cfa67230432b91ac`.
- Production checkout: `/home/sfkilvrs/3dprinthub`, branch `release/phase50-a2j-hero-20260915`; exact clean deployed SHA matches the runtime SHA above.
- Verified rollback root: `/home/sfkilvrs/3dprinthub-deploy-backups/20261010-151538-phase50-a2w-service-seo`.
- Use only the dedicated router and candidate SHA-pinned runner; Search Console was not changed.

## 2026-09-16 A2J release/Production paths
- Canonical Windows development root remains `D:\projects\3DPrintHub`.
- Isolated Hero release worktree: `D:\projects\3DPrintHub-a2j-release`.
- Production/release branch: `release/phase50-a2j-hero-20260915`.
- Production runtime source at A2J acceptance: `859b9e77de1c8ecd5c53a9c395382b35579f78b4`.
- Dedicated A2J Phase doc: `docs/phases/PHASE50_A2J_STANDALONE_SLICED_3D_HERO.md`.
- Guarded continuation runners: `scripts/host/phase50_a2j_description_seed_deploy.sh` and `scripts/host/phase50_a2j_seed_resume.sh`.
- Verified A2J rollback root: `/home/sfkilvrs/3dprinthub-deploy-backups/20260916-030333-phase50-a2j-description-seed`.
- Reverse management stays Windows `127.0.0.1:22024` -> Host bridge `127.0.0.1:22224` -> `/home/sfkilvrs/3dprinthub`.
- Production Python/MySQL/static remain `/home/sfkilvrs/virtualenv/3dprinthub/3.12/bin/python`, `sfkilvrs_EmiAdmin_3dprinthub`, `/home/sfkilvrs/public_html/static`.
- Canonical Catalog SQLite remains `D:\projects\3dprinthub-catalog-manager\catalog.sqlite3`; A2J did not move or replace Windows Product authority.

## 2026-09-15 permanent execution topology
- Local repository: `D:\projects\3DPrintHub`, operated through the connected Windows Remote Desktop device.
- Production operator path: Windows `127.0.0.1:22024` -> Host authenticated bridge `127.0.0.1:22224` -> `/home/sfkilvrs/3dprinthub`.
- Persistence authority: cPanel cron watchdog + `scripts/host/phase50_reverse_tunnel_bootstrap.sh`; other project tunnels are out of scope.

## 2026-09-15 Client handoff deploy paths
- Candidate GitHub commit before runner commit: `dd1e770abd26438021d9728a7ee616c89429e137`.
- Current verified Production source: `70a74e6f21113ae6bc5ed1f679d1e57e4e5a8eb7`.
- Dedicated deploy runner: `scripts/host/phase50_client_handoff_deploy.sh`.
- Store reset backup helper: `scripts/host/phase50_store_reset_prepare.py`.
- Reverse operator loopback: `127.0.0.1:22024`; Host bridge loopback: `127.0.0.1:22224`.
- Production root/Python/MySQL/static remain `/home/sfkilvrs/3dprinthub`, `/home/sfkilvrs/virtualenv/3dprinthub/3.12/bin/python`, `sfkilvrs_EmiAdmin_3dprinthub`, `/home/sfkilvrs/public_html/static`.

## 2026-09-14 Product #62 acceptance / stale-public pending paths
- Local/live GitHub source: `07772ca9247357ff63d2395eea9eed70780c9a68`.
- Current verified Production source: `70a74e6f21113ae6bc5ed1f679d1e57e4e5a8eb7` (clean).
- Product #62 canonical pre-write Catalog backup: `D:\projects\3dprinthub-backups\phase50-profile62-write-20260914-152628\catalog-before-profile62-write.sqlite3`.
- Product #62 Production prepublish MySQL backup: `/home/sfkilvrs/3dprinthub-deploy-backups/20260914-152920-product62-prepublish/database-before-3i53.sql.gz`.
- Stale-public source/env rollback bundle: `/home/sfkilvrs/3dprinthub-deploy-backups/20260914-151721-phase50-stale-public-orderability`.
- Catalog #62 -> Host asset 140 -> Site Product 18 `/store/product/fanart-solidarity-bear/` -> orderable Variant 884.
- Catalog #84 -> Site Product 19 `/store/product/halloween-samhain-pumpkin-led-goth-tealight-holder/`; currently 0 orderable Variants.

## 2026-09-14 ERR-49-138
- Stale-public deploy runner: `scripts/host/phase50_stale_public_orderability_deploy.sh`.
- Rollback branch: `backup/pre-err49-138-stale-public-orderability-20260914` -> `70a74e6...`.
- Pre-repair Catalog backup: `D:\projects\3dprinthub-backups\phase50-profile-repair-preview-20260914-145936\catalog-before-profile-repair.sqlite3`.

## 2026-09-14 ERR-49-135 sales repair paths
- Production baseline before orderability hotfix: `6569e5a9ec7e75da7185b851fc6eea82cd7fc0ea`.
- Dedicated deploy runner: `scripts/host/phase50_orderable_publish_contract_deploy.sh`.
- Pre-refinalize backup retained: `D:\projects\3dprinthub-backups\phase50-image-refinalize-20260914-142031`.
- Pre-publish #62/#84 backup retained: `D:\projects\3dprinthub-backups\phase50-prepublish-62-84-20260914-142108`.
- Current Site mappings needing orderability repair: Catalog #62 -> Site #18; Catalog #84 -> Site #19.

## 2026-09-14 owner-license sales retry paths
- Current verified Production runtime: `6569e5a9ec7e75da7185b851fc6eea82cd7fc0ea`.
- Fresh canonical Catalog pre-retry backup: `D:\projects\3dprinthub-backups\phase50-owner-license-retry-20260914-141227\catalog.sqlite3`.
- Published Site Products: #16 `/store/product/majestic-hydra-voronoi-art-sculpture/`; #17 `/store/product/flexi-mini-seal/`.

## 2026-09-14 A2I + Bridge verified Production checkpoint
- Verified Production source: `44a7be91057c60891960fbb9d9b4f53780273c33` on canonical branch.
- Combined deploy runner: `scripts/host/phase50_a2i_bridge_hero_combined_deploy.sh`.
- Verified rollback backup: `/home/sfkilvrs/3dprinthub-deploy-backups/20260914-130234-phase50-a2i-bridge-hero`.
- Production root/Python/MySQL/static/media paths are unchanged from the verified reverse-tunnel profile.
## 2026-09-13 Reverse tunnel E2E verified paths
- Current Production/Local/GitHub checkpoint at verification: `d7cf71dceca95e191a118336c7004683083278ee`.
- Windows operator loopback: `127.0.0.1:22024`; Host bridge loopback: `127.0.0.1:22224`.
- Windows public endpoint: `37.255.236.184:443`; Windows LAN SSH target: `192.168.0.23:22`; Host source IP: `89.39.208.237`.
- Windows tunnel identity: `PrintHubTunnel`; authorized key file is protected under `C:\ProgramData\ssh\printhubtunnel_authorized_keys`.
- Host private tunnel state: `/home/sfkilvrs/.config/reverse-host-bridge/3dprinthub/`; the FTPS account is chrooted so the same location appears in WinSCP as `/.config/reverse-host-bridge/3dprinthub/`.
- Protected Windows operator token file: `C:\Users\Emad-PC\AppData\Local\3DPrintHub\reverse-host-bridge\operator.token`; record path only, never token value.
- Production root `/home/sfkilvrs/3dprinthub`; Production Python `/home/sfkilvrs/virtualenv/3dprinthub/3.12/bin/python`; MySQL `sfkilvrs_EmiAdmin_3dprinthub`.
- Onboarding rollback evidence: `/home/sfkilvrs/3dprinthub-deploy-backups/20260913-094206-reverse-tunnel-onboarding`.

## 2026-09-13 Reverse tunnel operations paths
- Reference standard source: Asal branch `ops/reverse-tunnel-remote-management-20260912` / commit `7948a7c`.
- 3DPrintHub runbook: `docs/operations/REVERSE_TUNNEL_REMOTE_MANAGEMENT.md`.
- Operator scripts: `scripts/operator/reverse_host_bridge.py`, `start_reverse_host_bridge.sh`, `invoke_reverse_host_bridge.ps1`.
- Windows public endpoint: `37.255.236.184:443/tcp`; LAN SSH target `192.168.0.23:22`; project loopback `127.0.0.1:22024`.
- Windows tunnel account: `PrintHubTunnel`; authorized-key file under ProgramData SSH; key value remains outside docs/Git/chat.
- Windows firewall profile: `ChatGPT-ReverseTunnel-3DPrintHub`, source `89.39.208.237/32`, local `192.168.0.23:22`.
- Production project root remains `/home/sfkilvrs/3dprinthub`; bridge base is that verified root.
- Production bridge Python remains `/home/sfkilvrs/virtualenv/3dprinthub/3.12/bin/python`; Host bridge loopback port is `22224`.
- Host private tunnel key and bridge token must live outside Git under the Host account; exact file locations are provisioned during first-use onboarding and then recorded without secret values.
## 2026-09-12 A2G current paths / Production baseline
- Current Host Git source (read-only FTPS verified 2026-09-13): `a320a0d346e4be573504978b23d197dc08f8bc2c`. Full A2G Production acceptance is still pending tunnel-based authenticated verification.
- Verified A2F backup: `/home/sfkilvrs/3dprinthub-deploy-backups/20260912-182234-phase50-a2f-storefront`.
- Production project: `/home/sfkilvrs/3dprinthub`; venv `/home/sfkilvrs/virtualenv/3dprinthub/3.12`; MySQL `sfkilvrs_EmiAdmin_3dprinthub`.
- Current A2G phase: `docs/phases/PHASE50_A2G_PUBLISH_MEDIA_ORDER_WIZARD.md`.
- A2G deploy runner: `scripts/host/phase50_a2g_publish_media_order_wizard_deploy.sh`.
- A2G source promotion already advanced Host from `7d0b3df...` to `a320a0d...`; do not rerun the old baseline deploy. Finish authenticated runtime/readiness/worktree acceptance after reverse tunnel onboarding.

## 2026-09-12 Production/FTPS/deploy paths — live reverified

- Explicit FTPS endpoint verified from owner Windows: `nphost4.parsblog.com:21` with TLS; account home maps to `/home/sfkilvrs` and exposes canonical project `/home/sfkilvrs/3dprinthub`.
- Production Git branch ref read from Host: `agent/phase49-3i18-operator-bulk-ai-rebuild` → `e12fdaf281f7e08013e54c7cf936f8275127ab2b`.
- Verified 53G current-partial backup evidence: `/home/sfkilvrs/3dprinthub-deploy-backups/20260910-131314-phase49-3i53g-partial`.
- New Phase50.A.2F no-migration deploy runner: `scripts/host/phase50_a2f_storefront_production_deploy.sh`.
- Current deploy baseline expected by that runner: `e12fdaf281f7e08013e54c7cf936f8275127ab2b`.
- Production receiver endpoint `https://3dprinthub.ir/api/catalog-bridge/v1/publish-readiness/` was authenticated from Windows Credential Store and returned `ready=true` with no blockers on 2026-09-12.

Historical path sections below remain evidence for earlier recovery stages but their “expected current Host source” values are not current.

## Phase49.3I.53G partial MySQL recovery paths — 2026-09-02
Production partial-recovery runner: `scripts/host/phase49_3i53_partial_0039_resume.sh`.
Original verified rollback set: `/home/sfkilvrs/3dprinthub-deploy-backups/20260902-211013-phase49-3i53`.
Fresh verified pre-migration DB backup: `/home/sfkilvrs/3dprinthub-deploy-backups/20260902-212529-phase49-3i53-resume/database-before-3i53.sql.gz`.
53G creates a new current-partial backup below:
`/home/sfkilvrs/3dprinthub-deploy-backups/<timestamp>-phase49-3i53g-partial`.
Expected current Host source before 53G recovery: `5f6c13ab879558cb66db3e316e0522c5e5783ae0`.
Exact tested 53G recovery checkpoint: `66e940e6e659f86e3783d78d091b3ff00acbf5aa`.

## Phase49.3I.53D backup helper — 2026-09-02
Production MySQL backup helper in Repository: `scripts/host/phase49_3i53_mysql_backup.py`.
Failed evidence backup root retained: `/home/sfkilvrs/3dprinthub-deploy-backups/20260902-203857-phase49-3i53`.
Its `database-before-3i53.sql.gz` is NOT a valid gzip restore artifact and must not be reused.
Current backup-fix checkpoint: `3b6254bf7700bb26b4af63d21e31e56e7700877c`.

## Phase49.3I.53C verified Production paths — 2026-09-02
Host audit effective paths:
- Static: `/home/sfkilvrs/public_html/static`;
- Media: `/home/sfkilvrs/3dprinthub/media`;
- Private Media: `/home/sfkilvrs/3dprinthub/private_media`;
- Bridge pending: `/home/sfkilvrs/3dprinthub/imports/desktop_catalog/pending`;
- deploy backups: `/home/sfkilvrs/3dprinthub-deploy-backups/<timestamp>-phase49-3i53`;
- Production deploy runner: `scripts/host/phase49_3i53_production_deploy.sh`.

Verified Host baseline: `198fa8e41ea4f4d87eb287ba69c91076acc78d62`.
Rollback branch: `rollback/phase49-3i53-predeploy-host-198fa8e-20260902`.
Deploy-runner checkpoint: `5c5f087ae26e78c106984cf3c92e9b322537f203`.

## Phase49.3I.53B Host evidence — 2026-09-02
Verified Host project Python: `/home/sfkilvrs/virtualenv/3dprinthub/3.12/bin/python`.
System `python3`: unavailable in the login shell.
Actual read-only Host HEAD observed: `198fa8e41ea4f4d87eb287ba69c91076acc78d62`.
Untracked Host evidence currently blocking clean-worktree gate: `/home/sfkilvrs/3dprinthub/ls-output.txt`; SHA256 `8e01c07fcdf242fdc9be7de5a3a9b86cd7f0244e37ace629bc22d10ac1bee738`.
Updated audit runner contract: `scripts/host/phase49_3i53_production_readonly_audit.sh <target-sha> <verified-host-head>`.

## Phase49.3I.53 Site/Host paths — 2026-09-02
Production read-only audit runner in Repository: `scripts/host/phase49_3i53_production_readonly_audit.sh`.
Site receiver readiness endpoint after deploy: `https://3dprinthub.ir/api/catalog-bridge/v1/publish-readiness/`.
The runner is executed from the verified GitHub commit without permanently editing Production source during the audit.

Current 3I.53 final code checkpoint: `62ce5c3393a888cc1a027e4ca6bbb88f189bc845`.
Current 3I.53 Site/Product Admin run: `33652584032` PASS.
Current 3I.53 Qt run: `33653229142` PASS.
Current 3I.53 Portable run: `33653229400` PASS.
Current Windows packaged runtime: `62ce5c3393a888cc1a027e4ca6bbb88f189bc845`.
Windows artifact ID: `9855771656`.
Windows EXE SHA256: `a6bebd3c10a56aac1c65a58d5ffb1029382e98c7b0782a4b034a315e60c2f1ed`.

# PROJECT PATHS AND ENVIRONMENTS

Last Verified: 2026-09-02 from Repository + GitHub Actions + prior owner Production verification. Re-verify actual Local/Host state again before operations.

## LOCAL / WINDOWS
OS: Windows / PowerShell
Project Root: `D:\projects\3DPrintHub`
Catalog Center Source: `D:\projects\3DPrintHub\catalog_center`
Mature Tk Launcher: `D:\projects\3DPrintHub\catalog_center\launch.py`
Parallel Qt6 Preview Launcher: `D:\projects\3DPrintHub\catalog_center\qt_launch.py`
Qt6 Presentation Package: `D:\projects\3DPrintHub\catalog_center\qt6`
Qt6 Preview Requirements: `D:\projects\3DPrintHub\catalog_center\requirements-qt6.txt`
Venv: `D:\projects\3DPrintHub\.venv`
Django DB: `D:\projects\3DPrintHub\db.sqlite3`
Persistent Catalog Root: `D:\projects\3dprinthub-catalog-manager`
Catalog SQLite: `D:\projects\3dprinthub-catalog-manager\catalog.sqlite3`
Canonical downloaded Product images: `D:\projects\3dprinthub-catalog-manager\collected\<source_code>\<external_id>\images`
Canonical finalized SEO images: `D:\projects\3dprinthub-catalog-manager\collected\<source_code>\<external_id>\seo_images`
Historical mature refetch folders below the same Source directory: `<external_id>_refresh_latest`, `<external_id>_refetch_<timestamp>`, `<external_id>_bulk_refetch_<timestamp>` (read-only image compatibility)
Legacy Installed Application Root (retained/read-only fallback): `D:\projects\3dprinthub_catalog_center`
Backups: `D:\projects\3dprinthub-backups`
Runtime Logs: under persistent Catalog data root, including `logs\phase49_3f\YYYY-MM-DD\workflow-*.jsonl` and acquisition diagnostics `logs\acquisition\acquisition-YYYY-MM-DD.jsonl`
Canonical validated pre-49.3I Runner: `D:\projects\3DPrintHub\RUN_PHASE49_3H_LOCAL_GATE.ps1`
Canonical current Local gate: `D:\projects\3DPrintHub\RUN_PHASE49_3I42C_LOCAL_GATE.ps1` (`49.3I.52.2`)
Crawl ledger continuation table: Catalog SQLite `crawl_listing_state` (additive; mature `discovered_urls` remains identity ledger)
Rejected Product physical purge boundary: only under persistent Catalog `collected\` root; source URL/external ID tombstone stays in Catalog SQLite.

## GITHUB
Repository: `farazha2203/3dprinthub`
Active Development Branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`
Current 3I.52G runtime/CI checkpoint: `bf1fafdb38233a23e13a5715ffac72f772412005`
Current 3I.52G Qt run: `33644903042` PASS
Current 3I.52G Portable run: `33644902962` PASS
Current Admin shell CI runtime: `27335832e90c35dd95bb8a686dd89d1efd46dc8f`
Current Store/Profile/Filament CI runtime: `d519a360e65b79db4b62af206b95f63c3539bc12`
Current Store/Profile/Filament CI run: `33059883188` PASS
Current Windows packaged runtime: `bf1fafdb38233a23e13a5715ffac72f772412005`
Catalog Center: `8.9.10` / build `2026.09.02.1`
Windows artifact ID: `9852476786`
Windows EXE SHA256: `f3e0bce9e5d3b40317b5fd37cff8a5fc6ff1d5a2cef6f5b1bf84dc6f6699c310`
Last owner Local automated gate: PASS at local head `2cdb356fca6d6c4c4bcd0edf203acf8e24bab2b9`; Local Django SQLite is through `store.0039`; backup `D:\projects\3dprinthub-backups\phase49-3i35-resume-20260827-142404\django-local-before-0039.sqlite3`.
Delivery: GitHub-first only; no standalone chat patches/scripts and no permanent direct Production source edits.

## PRODUCTION
Project Root: `/home/sfkilvrs/3dprinthub`
Venv: `/home/sfkilvrs/virtualenv/3dprinthub/3.12`
Python: 3.12.13
Django: 6.0.7
Database Engine: MySQL
Database Name: `sfkilvrs_EmiAdmin_3dprinthub`
Static Base: `/home/sfkilvrs/public_html/static`
Media Base: `/home/sfkilvrs/public_html/media`
Private Media: `/home/sfkilvrs/3dprinthub/private_media`
Passenger Restart Pattern: `mkdir -p tmp && touch tmp/restart.txt`
Current verified Production application commit: `c283864290f9c989a9fcdf24ee8eef519560e917`
Latest verified rollback backup: `/home/sfkilvrs/3dprinthub-deploy-backups/20260826-143650`
Previous incomplete pre-deploy audit backup retained for evidence: `/home/sfkilvrs/3dprinthub-deploy-backups/20260826-143245`

## PRIVATE / PURCHASED ADMIN ASSETS
Velzon vendor assets are expected privately at runtime under `static/velzon_master/` and are intentionally gitignored in the public Repository. Production verification confirmed required Bootstrap RTL, app RTL, layout.js and Bootstrap bundle files are present. Public GitHub stores only project-owned Django/Velzon adapter CSS/JS/templates.

## DOMAIN
Main: `https://3dprinthub.ir`

## Production Git caveat
The current Host `remote.origin.fetch` still tracks only `+refs/tags/v0.33.0:refs/tags/v0.33.0`; normal `git fetch origin` does not update the active branch remote-tracking ref. Per `ERR-50-007`, verify the live branch with `git ls-remote` and explicitly fetch `refs/heads/agent/phase49-3i18-operator-bulk-ai-rebuild` to `FETCH_HEAD`, then verify SHA/ancestry and use ff-only merge.

## Production shell caveat
This cPanel environment did not provide a reliable `/dev/fd` path for Bash process substitution during deployment backup. Per `ERR-50-010`, avoid `< <(...)` in Production deployment scripts; use the Production Python runtime or portable temporary-file approaches for enumeration/copy operations.

## Safety
- Do not assume `.env` paths equal defaults; inspect runtime settings before Production operations.
- Do not assume Local SQLite and Production MySQL behavior are identical.
- Dirty Local/Host worktree: STOP/INSPECT; no reset/delete shortcut.
- Before Production migration verify exact project root, branch, commit, Python venv, DB vendor/name, backup target and rollback.
- JSON/API smoke payloads are data, not executable source; use `python - <args>` and explicit `json.load` when verifying endpoint responses.

## 2026-10-08 — Current A2T Google release paths/state override

This section supersedes older Production-HEAD examples above; historical entries remain audit evidence.

- Primary development root: `D:\projects\3DPrintHub`.
- Clean A2T release worktree: `D:\projects\3DPrintHub-release-a2t-20261008`.
- Release branch: `release/phase50-a2t-google-indexing-20261008`.
- Released runtime source: `2b85a9c0d5d4a79219182bc9b986a5a81e70ed50`.
- Production root: `/home/sfkilvrs/3dprinthub`.
- Production branch label remains `release/phase50-a2j-hero-20260915`; do not use its stale remote-tracking name as source authority. Exact live GitHub target must be resolved with `git ls-remote` and explicit `FETCH_HEAD` per ERR-50-007.
- Dedicated Host access remains the registered 3DPrintHub reverse route through Windows loopback `127.0.0.1:22024`.
- A2T deploy runner: `scripts/host/phase50_a2t_google_indexing_deploy.sh`.
- Pre-deploy rollback: `/home/sfkilvrs/3dprinthub-deploy-backups/20261008-112619-phase50-a2t-google-indexing`.
- Pre-index-toggle rollback: `/home/sfkilvrs/3dprinthub-deploy-backups/20261008-112838-pre-google-indexing-toggle`.
- Public Google endpoints: `https://3dprinthub.ir/robots.txt`, `https://3dprinthub.ir/sitemap.xml`, `https://3dprinthub.ir/sitemap-images.xml`.

## 2026-10-08 — Product Schema release canonical verified runtime
- Production root remains `/home/sfkilvrs/3dprinthub`; live code SHA `8e9f395b93f6a31802b951a71fcabbc8171985af`.
- GitHub release branch `release/phase50-a2t-google-indexing-20261008` (runtime SHA as above; future documentation-only HEAD can be ahead without a new runtime deployment).
- Isolated Local fix worktree `D:\projects\.worktrees\3dprinthub\product-snippet-20261008`, branch `fix/phase50-product-snippet-20261008`; original `D:\projects\3DPrintHub` WIP untouched.
- Verified Host rollback `/home/sfkilvrs/3dprinthub-deploy-backups/20261008-203110-product-snippet`.
- Project-specific Windows↔Host remote bridge: `127.0.0.1:22024`, through `D:\projects\.chatgpt-gateway\project-host.ps1 -Project 3dprinthub` only.
## 2026-10-10 — A2V Isfahan SEO release path
- Isolated release checkout: `D:\projects\.worktrees\3dprinthub\isfahan-seo-release-20261010`.
- Branch: `release/phase50-a2v-isfahan-seo-20261010`; exact Production baseline `0277018726cf02e565ba83eb724cfbf8acc523fb`.
- Active phase: `docs/phases/PHASE50_A2V_ISFAHAN_SEO_RELEASE.md`.
- Host deploy runner: `scripts/host/phase50_a2v_isfahan_seo_deploy.sh`; public acceptance script: `scripts/seo/phase50_a2v_public_smoke.py`.
- Dedicated Host route only: `D:\projects\.chatgpt-gateway\project-host.ps1 -Project 3dprinthub`, Windows loopback `127.0.0.1:22024` to Host bridge `127.0.0.1:22224`.
## 2026-10-10 — A2V Production runtime
- Runtime SHA: `dc229de53db652ffe76464431c7271e5fbc25fae`; pushed release branch `release/phase50-a2v-isfahan-seo-20261010`.
- Host branch remains `release/phase50-a2j-hero-20260915`, exact deployed SHA above, clean worktree.
- Verified rollback root: `/home/sfkilvrs/3dprinthub-deploy-backups/20261010-113529-phase50-a2v-isfahan-seo`.
- Current public landing: `https://3dprinthub.ir/store/services/3d-printing-isfahan/`.

## 2026-10-10 — A2W service SEO Local release paths
- Isolated release checkout: `D:\projects\.worktrees\3dprinthub\isfahan-seo-release-20261010`.
- Branch: `release/phase50-a2w-service-seo-20261010`; Host baseline: `dc229de53db652ffe76464431c7271e5fbc25fae`.
- Active phase: `docs/phases/PHASE50_A2W_SERVICE_SEO.md`.
- Guarded Host runner: `scripts/host/phase50_a2w_service_seo_deploy.sh`; public smoke: `scripts/seo/phase50_a2w_service_seo_smoke.py`.
- Production runtime SHA: `5a1a6ea08abf6400661fbeb80dec03446500e158`; verified rollback: `/home/sfkilvrs/3dprinthub-deploy-backups/20261010-120836-phase50-a2w-service-seo`.

## 2026-10-10 — A2X Local Studio discovery
- Isolated checkout: `D:\projects\.worktrees\3dprinthub\isfahan-seo-release-20261010`; branch `release/phase50-a2w-service-seo-20261010`.
- Candidate URL: `https://3dprinthub.ir/store/services/studio-props-and-photography-decor/`.
- Local-only until exact GitHub and dedicated Host release gates pass; production remains at verified runtime SHA `06f37f75cf01c1de3ddfeb06aafe97536f69d5b8`.
## 2026-10-13 — Existing footer correction
- Isolated checkout: `D:\projects\3DPrintHub-contact-current`.
- Release branch: `release/phase50-a2w-service-seo-20261010`; active work branch: `codex/site-contact-social-current`.
- Use only `scripts/host/phase50_a2w_service_seo_deploy.sh` through the dedicated 3dprinthub router for deployment.
- 2026-10-13 footer/reviews runtime SHA: `dd1d679a9033146849283a7851dceaa6396fa695`; rollback `/home/sfkilvrs/3dprinthub-deploy-backups/20261013-180246-phase50-a2w-service-seo`.
- 2026-10-13 footer-only social placement runtime SHA: `90011a529c74875faeebdefd583781645939cddb`; rollback `/home/sfkilvrs/3dprinthub-deploy-backups/20261013-185649-phase50-a2w-service-seo`.
## 2026-10-13 — Original footer A / PRODUCTION_VERIFIED
Owner-designated contact/map A is the shared footer; dark B removed. Map at top, address and branded WhatsApp/Instagram icons beneath it. Home, Store and customer page shells share it once; header social links absent; empty reviews hidden. Runtime 76f12e22c3ba62913ad0701abac986c9a7bbfb50; release/phase50-a2w-service-seo-20261010. Local and live/browser verification passed; versioned CSS resolves cache. Rollback /home/sfkilvrs/3dprinthub-deploy-backups/20261013-200026-phase50-a2w-service-seo.

## 2026-11-09 — Service Quote print-time basis bounded release
- Clean isolated Local worktree: `D:\projects\3DPrintHub-quote-time-basis-20261109`, branch `fix/website-quote-time-basis-20261109`, based on Production-verified finance source `3b6a74a7659a82f8dae440795afc90ee20c25d99`.
- Verified dedicated Windows router: `D:\projects\.chatgpt-gateway\project-host.ps1 -Project 3dprinthub`; Production root `/home/sfkilvrs/3dprinthub`, Host branch `release/phase50-a2j-hero-20260915`.
- GitHub-first SHA-pinned deploy runner `scripts/host/phase50_quote_time_basis_deploy.sh`; additive migration `website.0026_quote_print_time_scope` only. Do not touch unrelated project routes.
- Latest Production finance hotfix verified backup `/home/sfkilvrs/3dprinthub-deploy-backups/20261109-182334-finance-draft-html-hotfix`.

## 2026-11-09 — Verified finance Time Basis runtime
- Production Git HEAD: `df1be38355da6f3fa16ce5f480e5da81b5ae239a`, clean on `release/phase50-a2j-hero-20260915` at `/home/sfkilvrs/3dprinthub`.
- Website migrations `0025_quote_pricing_snapshot` and `0026_quote_print_time_scope` applied; no pending migrations. Valid full rollback: `/home/sfkilvrs/3dprinthub-deploy-backups/20261109-184700-quote-time-basis`.
- Local release worktree and GitHub branch remain `D:\projects\3DPrintHub-quote-time-basis-20261109` / `fix/website-quote-time-basis-20261109`. Runtime Host and local SHA agree at the verified release; any later documentation-only SHA must be labeled separately.

## 2026-11-10 — Service order finance / delivery local candidate
- Local isolated clean worktree: `D:\projects\3DPrintHub-order-cycle-20261110`; GitHub branch `fix/website-service-order-cycle-20261110`.
- Based on `f4cceba2`, a docs-only descendant of Production `df1be38355da6f3fa16ce5f480e5da81b5ae239a`; Host remains on this runtime until guarded deploy.
- Host dedicated router is `D:\projects\.chatgpt-gateway\project-host.ps1 -Project 3dprinthub`, reverse loopback 22024 -> 22224. Host /home/sfkilvrs/3dprinthub, MySQL sfkilvrs_EmiAdmin_3dprinthub; new additive migration Website 0027 only.
- Canonical D:\projects\3DPrintHub has large unrelated dirty WIP, do not mutate/reset.

## 2026-11-10 — Credit note and refund source path
- Isolated worktree `D:\projects\3DPrintHub-refunds-20261110`, Git branch `fix/website-service-credit-refund-20261110`, parent tested released SHA `b5687b8120ee8ec3cfe7ad68aa04a8c531cf1c95`.
- New guarded runner `scripts/host/phase50_service_credit_refund_deploy.sh`, expected Website `0028_service_credit_refund_ledger`, prior full backup `/home/sfkilvrs/3dprinthub-deploy-backups/20261110-103305-service-order-cycle`.
- Host via dedicated `D:\projects\.chatgpt-gateway\project-host.ps1 -Project 3dprinthub`; do not alter dirty canonical `D:\projects\3DPrintHub` or prior service-order worktree with docs WIP.

## 2026-11-10 — Store variant RMA isolated development
- Local source worktree: `D:\projects\3DPrintHub-store-rma-20261110`, branch `fix/store-variant-rma-20261110`, base deployed Host SHA `e9a088cfe7fc3ebcdcde49e70e31b8f59709478e`.
- RMA code: `store/rma_services.py`, `store/rma_admin.py`, `store/test_phase50_variant_rma.py`, `store/migrations/0043_store_variant_rma_stock_refund_audit.py`.
- Guarded release: `scripts/host/phase50_store_variant_rma_deploy.sh`; dedicated tunnel `D:\projects\.chatgpt-gateway\project-host.ps1 -Project 3dprinthub`; Host root `/home/sfkilvrs/3dprinthub` / MySQL `sfkilvrs_EmiAdmin_3dprinthub`.
- Dirty canonical `D:\projects\3DPrintHub` and docs-only other worktrees must be left untouched.

## 2026-11-10 — Store Variant RMA production path / rollback
- Host code SHA `0ae8d7851b803ddc8ab75be3adf35ac2a2d76a5a`, clean, migration `store.0043_store_variant_rma_stock_refund_audit`.
- Full verified source, `.env` and MySQL backup `/home/sfkilvrs/3dprinthub-deploy-backups/20261110-144004-store-variant-rma`; before/after live StoreRow fingerprint `824818d557a813b56df163d7308dfabf11fcc026f468ba145a4c0af570b46f12`.
- Source worktree `D:\projects\3DPrintHub-store-rma-20261110` on `fix/store-variant-rma-20261110`. GitHub docs-only closeout may be newer than live Host SHA. Dedicated tunnel `D:\projects\.chatgpt-gateway\project-host.ps1 -Project 3dprinthub`.
## 2026-12-07 Phase50 A2S order media release
- Active isolated worktree: `C:\Users\Emad-PC\.codex\worktrees\phase50-a2s-order-admin-thumbnails\3DPrintHub`; branch `codex/phase50-a2s-order-admin-thumbnails-release`.
- Canonical local checkout remains `D:\projects\3DPrintHub` and its unrelated dirty WIP is preserved.
- Production Host root `/home/sfkilvrs/3dprinthub`; branch `release/phase50-a2j-hero-20260915`; verified baseline `0ae8d7851b803ddc8ab75be3adf35ac2a2d76a5a`.
- Use only `D:\projects\.chatgpt-gateway\project-host.ps1 -Project 3dprinthub`; loopback 22024 forwards to project Host bridge 22224.
- Deploy runner: `scripts/host/phase50_order_media_thumbnail_deploy.sh`; exact GitHub branch `fix/store-variant-rma-20261110`. Do not reuse the older attachment/preview runner pinned to `a8796c...`.
- Last verified cPanel quota after the owner-requested old-backup cleanup: 1,934.36/2,000 MB; recheck before making a new full rollback.
## 2026-12-14 Host quota compaction
- Dedicated route: `D:\projects\.chatgpt-gateway\project-host.ps1 -Project 3dprinthub`; Host repo `/home/sfkilvrs/3dprinthub` remained clean at `ffacd85efb97a056d5065207e02b9afaf02b0c25`.
- cPanel showed 1.93 GB / 1.95 GB (99.04%) before compaction. After session recovery, Tools and Disk Usage still showed rounded 1.93 GB / 1.95 GB (99.05%); Disk Usage warns figures may not reflect recent changes. The Host filesystem itself had ample blocks; this is the per-account quota. No exact post-compaction quota number was observed.
- Preserved every rollback directory. Replaced only one byte-identical `source-before.tar.gz` copy with a hard link to its retained duplicate; both SHA manifests still verify. No backup snapshot was removed.
- Preserved the 14,840,301-byte `stderr.log` as `/home/sfkilvrs/3dprinthub/stderr.log.20261214.gz` (118,268 bytes; decompressed SHA256 verified), then truncated the live log in place so the current inode/path remains writable. Restore archived history with `gzip -dc stderr.log.20261214.gz >> stderr.log`.
- Estimated physical recovery: about 31.8 MB. Recheck cPanel account quota and require the deploy runner's full reserve before any deployment; do not infer quota success from Host `df`.

## 2026-12-14 Phase 50.A.3 Store payment deployment
- Production: `/home/sfkilvrs/3dprinthub`, Host branch `release/phase50-a2j-hero-20260915`, release SHA `73087f04adff86a07aaaaf84c79cc0c357015227`, MySQL `sfkilvrs_EmiAdmin_3dprinthub`.
- Rollback: `/home/sfkilvrs/3dprinthub-deploy-backups/20261214-185639-phase50-a3-store-online-payment` (21,317,527 bytes; source, `.env`, full MySQL archive, hashes and gzip check verified).
- Runner: `scripts/host/phase50_a3_store_online_payment_deploy.sh`, invoked via `D:\projects\.chatgpt-gateway\project-host.ps1 -Project 3dprinthub`; real 48/32 MiB probes and full rollback passed.
- Post-deploy: Store.0044 applied, migration plan empty, 13 finance/order/source changelists HTTP 200, public Home and Store HTTP 200. User-reported StorePayment, Payment, PaymentLedgerEntry and SiteSetting routes verified in authenticated browser.
- A separate real 16 MiB post-deployment allocate/fsync/remove probe passed. cPanel UAPI continued to report 51,367,936 bytes free after backup; treat this as a reported/cached value, not precise headroom.
- Preserve Host `stderr.log.20261214.gz`; only untracked Host item after deployment and its SHA was verified unchanged. Global online gateway remains disabled; Merchant ID is not configured.
