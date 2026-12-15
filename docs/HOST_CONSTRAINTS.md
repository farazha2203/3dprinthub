## 2026-12-12 quota snapshot — Enamad template release
Read-only cPanel Quota get_local_quota_info returned 2,075,529,216 bytes used of 2,097,152,000 (~20.6 MiB free); filesystem df reports ample blocks but is not the account quota authority. quota is absent and generic DiskUsage UAPI module is unavailable. The Enamad deploy runner must use StatsBar get_stats display=diskusage, verify a real 4 MiB reserve, require at least 8 MiB free, back up only the changed template and roll back by exact Git baseline. No backup pruning or unrelated Host fallback.
## 2026-12-08 — Phase50.A2U customer journey no-migration follow-up
- Current exact Host baseline: `6f2ec56d876889279a6a60f3abec2b2d0b4f8d15`, clean branch `release/phase50-a2j-hero-20260915`; identity and dedicated tunnel verified read-only.
- Candidate release branch: `release/phase50-a2u-order-journey-base-20261207`; guarded runner `scripts/host/phase50_a2u_customer_journey_polish_deploy.sh` is pinned to the baseline and enforces a strict no-migration delta, current cPanel StatsBar headroom, 48/32 MiB real reservation probes, changed-source/.env/full-MySQL checksums, a 28 MiB backup cap, ff-only promotion and public CSS/private-route smoke.
- Deployment is not yet run. Execute only after the release branch contains the exact tested commit and all checks pass; stop on quota, Host identity, migration, backup or ancestry mismatch.

## 2026-10-13 A2Z public contact successor
- Host identity was reverified through the dedicated project router: `sfkilvrs@nphost4.parsblog.com`, `/home/sfkilvrs/3dprinthub`, clean branch `release/phase50-a2j-hero-20260915`, exact source `f9d7968d0e157326bff3c060cfa67230432b91ac`.
- That exact Host source is an ancestor of live GitHub branch `release/phase50-a2w-service-seo-20261010`; the isolated candidate is based on its current GitHub tip `9a546de40fa3bce0d13dc50b06fc21f2b551741f`.
- Use only `scripts/host/phase50_a2w_service_seo_deploy.sh` through `D:\projects\.chatgpt-gateway\project-host.ps1 -Project 3dprinthub`, passing the verified Host SHA explicitly as `BASE`. The runner retains quota, actual reserve, MySQL identity, empty migration plan, source/.env/full-DB backup, strict allowlist, ff-only and Passenger/public-smoke checks.
- A2Z completed on exact runtime SHA `d196edc6a3dffc54add147a9d4b4c7cf49b62895`; guarded quota/reserve, full source/.env/MySQL backup, identity, empty migration plan, ff-only, restart and public Home/Store social smoke all passed. Rollback root: `/home/sfkilvrs/3dprinthub-deploy-backups/20261013-162447-phase50-a2w-service-seo`.

## 2026-09-20 A2R Production preflight transport block
- Central Windows router selection/REST invocation was locally repaired with a verified backup; this did not change application source or Production.
- Dedicated 3DPrintHub route remains unavailable: Windows loopback `127.0.0.1:22024` has no listener and no active `ssh.exe` reverse-tunnel process was observed.
- Therefore authenticated Host identity/DB/migration preflight, backup and deploy are fail-closed.
- Do not use Retoucher/Asal/Farataz/IRWiFi routes, FTPS, browser/cPanel or the unrelated WinBox/router as a fallback. Resume Host work only when the dedicated 3DPrintHub reverse tunnel is healthy.

## 2026-09-19 canonical Product media routing constraint
Current live Django settings resolve `MEDIA_ROOT=/home/sfkilvrs/3dprinthub/media`, not the older public_html media default. Compact Product files use `p/<desktop-id>/<sha12>/<seo-basename>`. Production must expose only explicitly public prefixes through the restricted Django fallback route; adding `p/` is allowed, but imported working-media and arbitrary MEDIA_ROOT paths must remain unreachable. Do not move/copy Product media to public_html as a workaround.

## 2026-09-19 public static directory permission constraint
Repository-owned deploy runners use `umask 077` for private rollback material, but `collectstatic` must not create new public static directories under that private mode. For newly introduced public trees, temporarily use `umask 022` and explicitly verify directory traversal (`0755`) plus public HTTP/MIME for nested assets. ERR-49-170 proved that readable `0644` files below a `0700` directory are still unreachable to LiteSpeed.

## 2026-09-15 permanent Host execution rule
Production operations for 3DPrintHub must use the dedicated reverse-management path only: `127.0.0.1:22024` on Windows to authenticated Host bridge `127.0.0.1:22224`. Do not substitute Retoucher/Asal tunnels. The one-minute cPanel watchdog is mandatory persistence infrastructure and must run the repository-owned `phase50_reverse_tunnel_bootstrap.sh` under `flock`; if the tunnel disappears, repair/verify watchdog execution before asking the owner for routine Host commands.

## 2026-09-15 ERR-49-146 current handoff constraint
The 3DPrintHub reverse-management watchdog is not currently executing; Windows loopback 22024 is closed. Host private state is reachable read-only by FTPS, but FTPS must not be used to upload permanent source and does not provide command execution. The Host tunnel key fingerprint still exactly matches Windows `printhubtunnel_authorized_keys`, so key replacement is forbidden. Do not use another project tunnel. Client-handoff deploy/reset may resume only after the 3DPrintHub cPanel cron/bootstrap is restored and authenticated bridge identity passes.

## 2026-09-14 current sales/Host execution boundary
Production is freshly verified clean at `70a74e6f21113ae6bc5ed1f679d1e57e4e5a8eb7`, MySQL `sfkilvrs_EmiAdmin_3dprinthub`, empty migration plan and publish readiness true. Live GitHub is `07772ca9247357ff63d2395eea9eed70780c9a68` and its stale-public lifecycle tests/CI pass, but the current remote-command safety layer rejects Host Git mutation. Treat this as an execution-channel boundary, not authorization to bypass GitHub-first governance. Read-only verification and verified backups remain allowed; permanent Production source must still move only from approved GitHub code through an authorized Host execution path.

## 2026-09-14 ERR-49-138 deploy constraint
Deploy stale-public cleanup only from exact clean Production baseline `70a74e6f21113ae6bc5ed1f679d1e57e4e5a8eb7` using `scripts/host/phase50_stale_public_orderability_deploy.sh`. No migration, dependency, DB migration/write step or collectstatic is permitted by the runner; Product state changes occur later only through the canonical Catalog import path.

## 2026-09-14 ERR-49-135 deployment constraint
Production application baseline for the orderability hotfix is exact clean `6569e5a9ec7e75da7185b851fc6eea82cd7fc0ea`. Deploy only through `scripts/host/phase50_orderable_publish_contract_deploy.sh` from a live GitHub target. The runner is no-migration/no-DB-write/no-collectstatic, requires empty migration plan/readiness, checksum-verifies source/.env rollback evidence, ff-only promotes, restarts Passenger, and proves known-good Site Products #16/#17 still contain an actually orderable Variant. #62/#84 are repaired only afterward through the Windows Catalog publish path; do not hand-edit their Production Variants.

## 2026-09-14 owner-license parity current Production constraint
Current Production source is `6569e5a9ec7e75da7185b851fc6eea82cd7fc0ea`, clean after the guarded no-migration owner-license deploy. The Host now treats explicit `source_license_owner_approved=1` as effective business approval while preserving raw source `commercial_status` evidence. Product #628/#634 strict public visibility and browser Cart wiring are verified. Future publication must still use current Catalog factual gates, fresh Local backup, authenticated receiver readiness, strict ACK/public verification, and bounded batches.

## 2026-09-14 A2I + Bridge current Production constraint

Current verified Production source is `44a7be91057c60891960fbb9d9b4f53780273c33`, clean after the combined A2I + ERR-49-125 promotion. MySQL remains `sfkilvrs_EmiAdmin_3dprinthub`; required migrations are applied and plan is empty; publish readiness is true. Verified rollback evidence is `/home/sfkilvrs/3dprinthub-deploy-backups/20260914-130234-phase50-a2i-bridge-hero`. Do not rerun the old Bridge-only `443d1b70` baseline runner. Future deployment planning must start from fresh read-only verification of this newer Host state.
## 2026-09-13 Reverse management E2E verified constraint

The 3DPrintHub shared Host is now manageable through the proven Asal pattern without inbound Host SSH: Host `89.39.208.237` opens outbound SSH/443 to Windows `37.255.236.184:443`; dedicated non-admin `PrintHubTunnel` exposes only Windows loopback `127.0.0.1:22024`, forwarding to authenticated Host bridge `127.0.0.1:22224`. Both bridge and tunnel background processes were verified alive. Tokens/private keys remain outside Git/chat.

Authenticated identity and repository audit proved Production is `sfkilvrs@nphost4.parsblog.com`, root `/home/sfkilvrs/3dprinthub`, clean branch `agent/phase49-3i18-operator-bulk-ai-rebuild`, source `d7cf71dceca95e191a118336c7004683083278ee`. MySQL/migration/readiness/public HTTP gates pass. This transport authorizes remote diagnostics and guarded repository-owned operations; it does NOT authorize permanent direct Production source edits or bypass GitHub-first, backup, migration-plan or rollback rules.

Windows caveat: running `sshd -t` from a non-elevated process can return 255 because protected OpenSSH host private keys are unreadable to that process even while the Windows `sshd` service is healthy. Do not classify that return code alone as config failure; use elevated validation or verify service/listener/Event Log evidence. FTPS is account-chrooted: `/` maps to `/home/sfkilvrs`, so private Host state is `/.config/...` in WinSCP.

If the reverse tunnel dies, first verify current Local/GitHub/Host identities and protected state, then reuse `scripts/host/phase50_reverse_tunnel_bootstrap.sh`; do not broaden the Windows firewall or expose the Host bridge publicly.

## 2026-09-13 Reverse Host management transport constraint

3DPrintHub adopts the proven Asal shared-cPanel reverse-management pattern. Windows is prepared with dedicated non-admin `PrintHubTunnel`, project loopback `127.0.0.1:22024`, and source-restricted firewall access only from Host `89.39.208.237/32` to LAN SSH target `192.168.0.23:22`. Public Windows endpoint is `37.255.236.184:443/tcp`.

The Host does not require inbound sshd. It runs the authenticated command bridge only on `127.0.0.1:22224`, then opens outbound SSH/443 to Windows with remote forward `127.0.0.1:22024 -> Host 127.0.0.1:22224`. Bridge token and tunnel private key remain outside Git/chat.

Repository onboarding runner: `scripts/host/phase50_reverse_tunnel_bootstrap.sh`. It performs no migration, DB write, Git deploy, collectstatic or Passenger restart. Current Host source was reverified read-only on 2026-09-13 as `a320a0d346e4be573504978b23d197dc08f8bc2c`; public Home/Store and A2G JS/CSS are HTTP 200. Full A2G acceptance still requires authenticated Bridge/readiness and exact Host identity/worktree verification after the tunnel is live.

## 2026-09-12 Phase50.A.2G current Production constraint
Production is A2F-verified at exact source `7d0b3df03c3657106ebaf86d5f9123ba262495a5`; MySQL receiver is ready with Store 0036-0042 + Website 0024 applied. A2G promotion must start from that exact clean Host baseline, use live `git ls-remote` + explicit branch fetch/FETCH_HEAD + ff-only merge, prove no migration/requirements/settings delta and an empty migration plan, create verified source/environment/static rollback evidence, then collectstatic/restart/HTTP+Bridge verify. A2G introduces no migration.

Repository runner: `scripts/host/phase50_a2g_publish_media_order_wizard_deploy.sh`; its local bash syntax, no-migrate check and exact target-delta contract PASS. Do not reuse the older A2F runner as if its `e12fdaf...` starting guard were current. The cPanel parent shell strict-mode rule remains: use a subshell, never global interactive `set -e`.

## 2026-09-12 cPanel interactive-shell strict-mode constraint
Do not paste `set -e` or `set -Eeuo pipefail` directly into the parent cPanel interactive shell. A deliberate fail-closed status will terminate that shell and the web UI will show Reconnect. Wrap strict bootstrap logic in a subshell `( ... )`; repository deploy runners remain child Bash processes and may keep strict mode.

## 2026-09-12 Recovery complete / current deployment constraint

Live evidence supersedes the older “partial 0039” state below. Production source is `e12fdaf281f7e08013e54c7cf936f8275127ab2b`; authenticated publish-readiness on MySQL reports Store 0036–0042 and Website 0024 applied, complete required schema, `ready=true`, and no blockers. Do not rerun the 53F or 53G recovery runners against this recovered state.

For Phase50.A.2F use only `scripts/host/phase50_a2f_storefront_production_deploy.sh`. It is intentionally no-migration and must fail closed unless Host branch/head/worktree match the verified baseline, the live GitHub target is exact and fast-forward, the reviewed target contains no migration/requirements/settings delta, the current MigrationExecutor plan is empty, and receiver readiness is already true. It creates source/environment/static backups before source promotion and does not write the database.

FTPS is suitable for read-only evidence/file inspection but is not an approved replacement for GitHub-first source deployment. No permanent source file may be uploaded directly to Production over FTP/FTPS. Deployment still requires the cPanel shell/Git path so the Host can explicit-fetch `FETCH_HEAD`, ff-only merge, collectstatic, restart Passenger and run verification.

## Phase49.3I.53G MySQL partial-migration constraint — 2026-09-02

Current Production must be treated as partial DB migration state:
- source HEAD expected `5f6c13ab879558cb66db3e316e0522c5e5783ae0`;
- Website 0024 + Store 0037/0038 applied;
- Store 0039 not recorded and failed mid-DDL;
- Store 0040–0042 pending;
- httpx 0.28.1 is installed in Production venv;
- collectstatic and Passenger restart for this release have not yet completed.

Do not:
- rerun the old 53F resume;
- fake 0039;
- manually drop duplicate columns;
- manually mark migration rows;
- restore an older DB over the partial state without a new decision.

Use only `scripts/host/phase49_3i53_partial_0039_resume.sh`. It must first reverify old rollback artifacts, then prove exact partial recorder/schema shape and take a fresh partial-state MySQL backup before any corrected migration is applied.

ProductVariant support_weight_grams is physically owned historically by 0033. Corrected 0039 aligns state via AlterField instead of AddField. Real-MySQL focused CI for AddFieldIfMissing passed in workflow `33666085743`.

## Phase49.3I.53F dependency/source-promotion constraint — 2026-09-02

Current Host source is no longer the predeploy baseline. Owner output proves `git merge --ff-only` completed to `b372586ab60234ec3faf3ce0624e07766db6ecce` before Django startup failed.

Therefore:
- do NOT rerun `phase49_3i53_production_deploy.sh` expecting baseline `198fa8e...`;
- use `scripts/host/phase49_3i53_postmerge_resume.sh` for this exact recovery state;
- verified rollback backup is `/home/sfkilvrs/3dprinthub-deploy-backups/20260902-211013-phase49-3i53`;
- DB is still pre-migration;
- target requirement delta from original baseline includes exact `httpx==0.28.1`;
- runtime dependency reconciliation must happen before target AI use;
- Site bootstrap itself must not require optional provider transport imports.

The resume runner must reverify rollback hashes/gzip/bundle before any new DB mutation, then create a fresh pre-migration DB dump after dependency recovery and before migration.

## Phase49.3I.53E Python helper import constraint — 2026-09-02

A Python helper executed from `/home/sfkilvrs/3dprinthub-deploy-backups/<timestamp>/` must not rely on cwd for importing the Django project. The deploy runner now passes:
`PHASE49_PROJECT_ROOT=/home/sfkilvrs/3dprinthub`.

The helper validates:
- `/home/sfkilvrs/3dprinthub/manage.py`;
- `/home/sfkilvrs/3dprinthub/config/__init__.py`;
and inserts that root into `sys.path` before `django.setup()`.

The failed `20260902-204716-phase49-3i53` backup directory is evidence only. Retry must use a fresh timestamped backup root.

## Phase49.3I.53D backup compression constraint — 2026-09-02

Do not treat a filename ending in `.gz` as a verified MySQL backup. The failed 20260902-203857 artifact demonstrated that attaching a child process directly to a Python `gzip.GzipFile` file descriptor writes raw bytes and bypasses the codec.

Current Production deploy must use `scripts/host/phase49_3i53_mysql_backup.py` through the repository deploy runner. Required success evidence before any source merge:
- helper prints `DATABASE_BACKUP_GZIP=VALID`;
- shell `gzip -t` passes;
- SHA256 manifest passes;
- runner prints `PREDEPLOY_BACKUP_VERIFIED=YES`.

The invalid `20260902-203857-phase49-3i53/database-before-3i53.sql.gz` is evidence only, not a restore backup. A retry must create a fresh timestamped backup root.

## Phase49.3I.53C audited deploy constraints — 2026-09-02

Verified Production before deploy:
- HEAD `198fa8e41ea4f4d87eb287ba69c91076acc78d62`;
- tracked/index worktree clean;
- Python 3.12.13 / Django 6.0.7 via project venv;
- MySQL `sfkilvrs_EmiAdmin_3dprinthub`;
- Store 0036 and Website 0023 applied;
- exact pending receiver chain Store 0037–0042 + Website 0024;
- Bridge token configured; active Material=13, PrintQuality=5;
- disk/inode headroom healthy; mysqldump available.

Use only `scripts/host/phase49_3i53_production_deploy.sh` for this promotion. It enforces the mature Host caveats:
- live branch verified by `git ls-remote`;
- explicit branch fetch to `FETCH_HEAD`;
- ff-only merge only;
- no process substitution;
- Production venv Python only;
- exact MySQL vendor/name before backup;
- checksum-verified database/source/environment/pending backups before migration;
- exact migration delta and MigrationExecutor plan;
- collectstatic without `--clear`;
- Passenger restart via `tmp/restart.txt`;
- authenticated Bridge health/readiness plus public home/store verification after restart.

Do not manually pre-run the pending migrations. Do not reset Host to the older documented c283 baseline. Do not delete persistent Media/Private/Pending data as a deployment shortcut.

## Phase49.3I.53B Host evidence correction — 2026-09-02

New verified Host facts:
- system/login-shell `python3` is not available;
- use `/home/sfkilvrs/virtualenv/3dprinthub/3.12/bin/python` for project Python probes;
- actual Host HEAD observed read-only is `198fa8e41ea4f4d87eb287ba69c91076acc78d62`;
- tracked worktree/index were clean, but `ls-output.txt` is an untracked old evidence/output file and must be inspected/preserved before clearing the repo;
- do not reset to stale documented `c283864...`; GitHub comparison shows current Host HEAD is 23 commits ahead on the same ancestry chain.

The Production read-only audit now takes:
`phase49_3i53_production_readonly_audit.sh <live-target-sha> <verified-current-host-head>`.

Strict clean-worktree remains mandatory before deployment. Untracked operational evidence should be moved reversibly outside the repository with hash verification rather than deleted blindly.

## Phase49.3I.53 receiver/deploy constraint — 2026-09-02

Before any new Product-receiver deployment, run the repository-owned read-only audit:
`scripts/host/phase49_3i53_production_readonly_audit.sh`.

The audit must prove:
- exact Host root/repository/current HEAD and clean worktree;
- live GitHub target SHA;
- Production Python/Django;
- effective DB vendor `mysql` and exact database `sfkilvrs_EmiAdmin_3dprinthub`;
- `manage.py check`, `makemigrations --check --dry-run`, actual `showmigrations store website`, and `migrate --plan`;
- effective Static/Media/Private/Pending paths;
- Bridge token configured state without printing the secret;
- active Material/PrintQuality prerequisites;
- relevant receiver schema evidence;
- disk/inodes and `mysqldump` availability.

A passing script means only **read-only pre-deploy evidence is complete**. It does not authorize migration by itself. Because 0037/0041/0042 contain data operations, a fresh verified MySQL dump and rollback source/environment backups are mandatory before deployment/migration.

The Desktop receiver-readiness endpoint is a second fail-closed gate: even after Bridge health succeeds, Product FTP/upload must not start unless the live Site reports `ready=true`.

# HOST / PRODUCTION CONSTRAINTS

Last Verified From Project Source of Truth: 2026-08-26.

## Environment
Host Type: shared hosting / cPanel-style production environment
Application Runtime: Python/Django under Passenger/LiteSpeed pattern
Project Root: `/home/sfkilvrs/3dprinthub`
Venv: `/home/sfkilvrs/virtualenv/3dprinthub/3.12`
Python: 3.12.13
Django: 6.0.7
Database: MySQL `sfkilvrs_EmiAdmin_3dprinthub`
Static Base: `/home/sfkilvrs/public_html/static`
Media Base: `/home/sfkilvrs/public_html/media`
Private Media: `/home/sfkilvrs/3dprinthub/private_media`
Current verified Production application commit: `c283864290f9c989a9fcdf24ee8eef519560e917`
Latest verified rollback backup: `/home/sfkilvrs/3dprinthub-deploy-backups/20260826-143650`

## Restrictions / Rules
- Production source changes must never be edited permanently on host; deploy only committed GitHub code.
- Before migrations, verify `connection.vendor == 'mysql'` and exact DB name. SQLite fallback means STOP.
- `.env` may override default paths/settings; inspect effective runtime settings before deploy.
- `mysqldump`/backup must succeed before Production schema migration. Missing/failed backup means STOP.
- Pending import files, media/private_media and `.env` are persistent data; do not delete/reset as a code-sync shortcut.
- Production deployment is forbidden until the required CI/Local gates and owner approval for that batch are complete.
- Purchased/private Velzon assets and fonts stay out of the public Repository and must be verified on the target Host when relevant.
- Dirty Host worktree means STOP/INSPECT; do not reset/stash/delete as a cleanup shortcut.

## Git fetch constraint — ERR-50-007
Current Host `remote.origin.fetch` tracks only `+refs/tags/v0.33.0:refs/tags/v0.33.0`. Therefore:
1. verify live branch SHA with `git ls-remote origin refs/heads/<branch>`,
2. explicitly fetch the exact branch with `git fetch --no-tags origin refs/heads/<branch>`,
3. read the fetched commit from `FETCH_HEAD`,
4. verify exact SHA + fast-forward ancestry,
5. use `git merge --ff-only "$FETCH_HEAD_SHA"`.
Do not trust stale `origin/<branch>` on this Host unless the refspec is deliberately corrected and re-verified.

## Shell portability constraint — ERR-50-010
This cPanel execution environment did not provide reliable `/dev/fd` support for Bash process substitution (`< <(...)`). Deployment scripts must avoid `/dev/fd`/process-substitution dependencies. Use the Production Python runtime for file enumeration/copy, or a portable temporary-file/pipeline approach.

## Verifier data constraint — ERR-50-011
API/JSON smoke payloads are data files, not Python scripts. When a heredoc Python verifier also needs file arguments, use `python - <json-path> ...` and parse with `json.load`. Never invoke `python <json-file>`.

## Restart
Correct Pattern:
```bash
mkdir -p tmp
touch tmp/restart.txt
```
Restart alone is not verification; follow with runtime verifier + HTTP/static/data smoke checks.

## Deployment Order
1. verify project root / branch / current Production HEAD / approved GitHub target
2. verify clean Host state
3. verify live branch SHA and explicit `FETCH_HEAD` path
4. `manage.py check`
5. `makemigrations --check --dry-run`
6. verify exact MySQL vendor/name and relevant applied migrations
7. `migrate --plan`
8. create fresh tracked-source + environment + MySQL backups and checksums
9. verify target fast-forward ancestry and migration-file delta
10. ff-only deploy from verified `FETCH_HEAD`
11. repeat Django/model/migration-plan gates; run only explicitly approved migration(s), otherwise no `migrate`
12. `collectstatic --noinput`
13. Passenger restart
14. runtime + HTTP + new static + Product/API/private-media verification
15. owner browser QA
16. update Repository documentation

## Known Host-Specific Concerns
- In-memory realtime warning (`store.W026`) is not a production multi-process solution; Redis/polling strategy is a separate architecture task.
- CKEditor4 warning is technical/security debt and should not be silently suppressed.
- MySQL conditional unique-constraint warnings are known; do not infer a new migration failure from those warnings alone.

Never assume Local Windows/SQLite behavior is valid on Production MySQL/Passenger.

## 2026-10-08 — Current Production verification override

Current verified Production Source is `2b85a9c0d5d4a79219182bc9b986a5a81e70ed50`; Host worktree is clean, Python is 3.12.13, database vendor/name are MySQL / `sfkilvrs_EmiAdmin_3dprinthub`, and the A2T release had zero planned migrations.

The visible Host branch label remains `release/phase50-a2j-hero-20260915` even though its historical remote branch head is not the live source lineage. This reinforces existing ERR-50-007: never derive Production target truth from the Host branch label or stale remote-tracking refs. Always use exact Host HEAD + `git ls-remote` target + explicit `FETCH_HEAD` + ancestry + ff-only promotion.

No new Host limitation was introduced by A2T. Existing CKEditor4, in-memory realtime and MySQL conditional-constraint warnings remain separate known debt.

## 2026-10-08 — cPanel account-level 2GB disk quota, independent of host filesystem
Source: authenticated Production `uapi --output=json StatsBar get_stats display=diskusage`.
Account cap 2000 MB. During Product schema release, account used 2040 MB, exceeding quota; Git loose-object creation failed despite 509GB filesystem free and 15% inode use. Only verified disposable pip cache (82.2MB) was purged via installed venv pip; quota then measured 1961/2000MB (~98%). Original Product media/DB/source backups/.trash remain preserved.
For all future deploys, require cPanel account quota headroom for fetch + verified source/env/MySQL backups, not just `df`; `quota` binary isn't available and `uapi DiskUsage get_disk_usage` module is missing; use `StatsBar get_stats display=diskusage`. Current headroom is narrow; pursue quota expansion or explicitly approved retention strategy rather than blind backup deletion.

## 2026-10-09 — Phase50.A2U updated cPanel quota safety gate
Latest authenticated 3DPrintHub dedicated reverse tunnel read-only: Host clean runtime c4cf19504081b8ccc9ed9cbeed392d44745a24ba, official cPanel account StatsBar used 1996 MB out of 2000 MB (~99.8%); **only 4 MB remain**. Previous protected full MySQL backup was approximately 3.75 MB gzipped, plus Git transfer/source/env/Passenger operational writes and safety margin. Do not claim safe Production deploy solely because a single DB dump might barely fit. Upgrade account quota or obtain explicit approval for retention-aware removal of checksum-proven redundant backups; never delete current milestone backups, customer data/media, application files, private secrets or valid rollback just to pass a quota gate. New Phase50.A2U changes remain GitHub/Local until headroom and fresh rollback are verified.

## 2026-10-09 — Verified quota cleanup and StatsBar refresh limitation
3DPrintHub authorized dedicated tunnel audited official account cPanel 1996/2000 MB (cached UI count). Verified physical backup root fell 501,992→319,036 KiB using four byte-identical 46,832,890-byte media archive hardlinks on the same filesystem; every original archive path, checksum, unique DB/source snapshots and Oct9 rollback remain available. cPanel Trash reduced 107,532→74,108 KiB deleting two specifically verified >30-day-old discarded Phase48 backup directories; later original backup and full recent Oct9 rollback retained. Absolutely no active `MEDIA_ROOT`, Product image, imported Product media, DB or Host source changed.
Official cPanel docs: Disk Usage can report stale values after deletion; account user `sfkilvrs` lacks privileges for the deprecated `cpapi2 --user` disk-usage cache refresh (setuids failed). An actual 24MiB fsynced write under `/home/sfkilvrs/3dprinthub-deploy-backups` PASS and temp file removed proves available writable space despite stale StatsBar _count; not proof of a new hosting quota limit. Dedicated A2U guarded Host deploy runner uses both official quota identity (must be 2000MB) and a 48MiB + 32MiB real fsynced temporary quota reserve before/after GitHub fetch; fail-closed if reserve cannot be established. No `df`-only deployment, no live source editing; fresh scoped source/env/full MySQL checksum-verifiable rollback required.
## 2026-10-10 — A2V Isfahan SEO guarded deploy
- Host scope remains `/home/sfkilvrs/3dprinthub`, branch `release/phase50-a2j-hero-20260915`, baseline `0277018726cf02e565ba83eb724cfbf8acc523fb`; only the dedicated 3DPrintHub reverse tunnel is permitted.
- Deploy requires fresh official cPanel StatsBar identity plus 48MiB and 32MiB real writable reserves, exact GitHub target SHA, clean exact baseline, matching MySQL identity, empty migration plan, and checksum-verified source/`.env`/full-MySQL backup before fast-forward.
- The runner writes an exact-SHA guarded source rollback procedure into the verified backup directory. No database migration or data write is part of A2V.
- Search Console authentication and owner sitemap submission are outside Host deploy authority. No Iran Post API/contract/tariff is established by this release.
## 2026-10-10 — A2V deployed and verified
- Host exact runtime SHA `dc229de53db652ffe76464431c7271e5fbc25fae` on `release/phase50-a2j-hero-20260915`; worktree clean. Dedicated tunnel only.
- Fresh pre-deploy cPanel StatsBar 1789/2000 MB; actual 48MiB and 32MiB reservations passed. Verified backup `/home/sfkilvrs/3dprinthub-deploy-backups/20261010-113529-phase50-a2v-isfahan-seo` contains source snapshots, protected `.env`, valid/checksummed MySQL gzip and checksummed guarded rollback script.
- No migrations or database writes. Public endpoints HTTP 200 and independent workstation 64/64 sitemap crawl PASS. Host-originated full crawl once timed out; retain as transient egress warning.

## 2026-10-10 — A2W service SEO deployment contract
- A2W is Local-only until exact GitHub SHA promotion. Use `scripts/host/phase50_a2w_service_seo_deploy.sh` via the dedicated project router; do not reuse an older runner with a different expected target.
- Expected Host runtime base remains `dc229de53db652ffe76464431c7271e5fbc25fae`; runner checks actual SHA, clean Host, MySQL identity, empty migration plan, exact branch SHA and strict delta allowlist.
- Before promotion, require fresh official account quota plus real 48/32 MiB write reserves and checksum-verifiable source, protected `.env`, full MySQL gzip, and guarded source rollback. If any fails, stop without Host source promotion.
- Runtime verification must discover both new paths from sitemap, verify HTTP 200, canonical, index/follow, title/description, Service JSON-LD and existing request-form prefill links.
- Deployment completed at `5a1a6ea08abf6400661fbeb80dec03446500e158`; rollback root `/home/sfkilvrs/3dprinthub-deploy-backups/20261010-120836-phase50-a2w-service-seo`; checksums, DB gzip, clean Host and 66/66 public crawl passed. No migration/DB write.

## 2026-10-10 — Home Hero note hotfix deployment
- Current verified Host baseline is `5a1a6ea08abf6400661fbeb80dec03446500e158`; use only the dedicated 3DPrintHub router and a new runner pinned to this exact baseline and A2W GitHub release branch.
- A template-only change still requires current branch/HEAD/clean-worktree, official quota + actual 48/32 MiB reserves, exact fetched SHA, MySQL identity/empty migration plan, and fresh checksummed source/.env/full-MySQL rollback before ff-only merge.
- Do not touch or backfill product images, gallery data, screenshot flows, or Search Console. Stop before promotion on any mismatch or failed reserve/backup gate.
- Acceptance: deployed exact SHA `06f37f75cf01c1de3ddfeb06aafe97536f69d5b8`; Host clean; quota 1801/2000 MB; 48/32 MiB real reserves PASS; source/env/full-MySQL/rollback integrity PASS; zero migrations/DB writes. Rollback root `/home/sfkilvrs/3dprinthub-deploy-backups/20261010-130050-phase50-a2w-home-hero-comment`.

## 2026-10-10 — A2X/A2Y service SEO confidentiality follow-up
- Exact Production runtime is `f9d7968d0e157326bff3c060cfa67230432b91ac` on Host branch `release/phase50-a2j-hero-20260915`; clean worktree and exact SHA reverified through the dedicated `3dprinthub` router.
- GitHub release branch `release/phase50-a2w-service-seo-20261010`; guarded follow-up promoted from verified Host SHA `23c3c699fb277eb29f001b7ae50cf8abd02af05c` with ancestry/ff-only.
- cPanel quota/reserves, protected source/.env/full MySQL backup checksums, gzip validation, correct MySQL identity and empty migration plan passed. No DB writes or migrations.
- All eight service routes passed post-restart public smoke, including negative assertions against equipment/model details. Verified rollback: `/home/sfkilvrs/3dprinthub-deploy-backups/20261010-151538-phase50-a2w-service-seo`.
- No direct source edits, alternate tunnel, Instagram action, or Search Console mutation.
## 2026-10-13 — Footer correction deployment boundary
This correction is deployed and Production-verified at runtime SHA `dd1d679a9033146849283a7851dceaa6396fa695`. Verified rollback: `/home/sfkilvrs/3dprinthub-deploy-backups/20261013-180246-phase50-a2w-service-seo`. Deployment used the project-specific reverse tunnel and guarded A2W runner; quota/reserves, rollback checksums, MySQL identity, empty migration, exact SHA, restart and live smoke passed.
## 2026-10-13 — Original footer A / PRODUCTION_VERIFIED
Owner-designated contact/map A is the shared footer; dark B removed. Map at top, address and branded WhatsApp/Instagram icons beneath it. Home, Store and customer page shells share it once; header social links absent; empty reviews hidden. Runtime 76f12e22c3ba62913ad0701abac986c9a7bbfb50; release/phase50-a2w-service-seo-20261010. Local and live/browser verification passed; versioned CSS resolves cache. Rollback /home/sfkilvrs/3dprinthub-deploy-backups/20261013-200026-phase50-a2w-service-seo.

## 2026-11-09 — Quote time-basis release constraints
Host source is currently `3b6a74a7659a82f8dae440795afc90ee20c25d99`, branch `release/phase50-a2j-hero-20260915`, production Django 6.0.7 / MySQL `sfkilvrs_EmiAdmin_3dprinthub`, `website.0025_quote_pricing_snapshot` applied and empty migration plan. The next approved delta may add only `website.0026_quote_print_time_scope` with `per_piece` default and scoped admin/template/test/docs files. Enforce preflight order #1 still draft/4 pieces/200 entered minutes/805000-Toman per-piece total and zero payments/ledger, otherwise STOP; verified fresh source/.env/full-DB backup and strict target SHA before migration. No manual real money or customer order data changes are authorized by the time-basis rollout.

## 2026-11-09 — Finance time-basis release achieved
Host is clean and PRODUCTION_VERIFIED at `df1be38355da6f3fa16ce5f480e5da81b5ae239a`, with Website `0025` and `0026_quote_print_time_scope` applied and empty migration plan. Exact host/database/invoice-shape checks passed with one draft Quote, 0 Payments and 0 Ledger entries. Verified backup `/home/sfkilvrs/3dprinthub-deploy-backups/20261109-184700-quote-time-basis` holds full source, env and MySQL with matching SHA256/gzip. The release did not change a customer's cost basis. Do not infer `batch` from quantity alone; only a verified print schedule can justify switching the live draft. Existing warnings CKEditor 4 unsupported / in-memory realtime are not introduced by this release.

## 2026-11-10 — Payment correction/Refund production safety guard
Before Website 0028 release verify clean SHA `b5687b8120ee8ec3cfe7ad68aa04a8c531cf1c95`, correct MySQL ID, exactly 0 recorded real customer payments/ledgers/refunds/deliveries and Order #1 unchanged. New refund code must never use live fake transactions or call a payout API. Require fresh full source/.env/MySQL backup + checksums and only one intended migration. Use read-only Admin/Quote/Public GET to verify. On mismatch stop and do not overwrite real records. Known CKEditor and in-memory realtime warnings remain separate maintenance.

## 2026-11-10 — StoreOrder/ProductVariant RMA deployment guard
Source exact clean Host `e9a088cfe7fc3ebcdcde49e70e31b8f59709478e`, correct MySQL, no pending migrations, Store 3798 variants/1 StoreOrder/1 StorePayment/0 ReturnRequest/0 InventoryMovement, Service Order #1 draft 805000 and zero paid/credits/refunds. New migration only Store.0043. Require verified source, env and complete SQL backup with SHA256/gzip and a before/after fingerprint of StoreOrder, StorePayment and all ProductVariant stock/reserved quantities. NEVER create fictitious live orders/payments/returns/stock to smoke-test; use admin read-only GET and sample schema/reconciliation. If real order counts or source SHA differ, halt the release and re-audit. Existing CKEditor 4, realtime in-memory and MySQL conditional unique notices remain unrelated.

## 2026-11-10 — Store.0043 Host launch verified
Guarded release PASS on exact Host SHA `0ae8d7851b803ddc8ab75be3adf35ac2a2d76a5a`; clean Git, no pending schema, all 3798 original ProductVariant stock and reservation counts plus Store orders/payments fingerprint identical before and after. Existing Store Order remains `payment_review` / `awaiting_review` / 945450 Toman, one StorePayment, 0 ReturnRequest, 0 inventory movement, 0 new inspection or refund ledger; Website Order #1 draft 805000 untouched. Full backup source/env/MySQL `/home/sfkilvrs/3dprinthub-deploy-backups/20261110-144004-store-variant-rma` validated. Do not re-run single-use migration runner on an already-migrated Host. Future RMA tests must use an isolated database; never simulate real financial or stock events on live buyer orders.
## 2026-12-07 Phase50 A2S exact Host and watchdog gate
- Fresh read-only identity: `sfkilvrs@nphost4.parsblog.com`, `/home/sfkilvrs/3dprinthub`, clean `release/phase50-a2j-hero-20260915` at `0ae8d7851b803ddc8ab75be3adf35ac2a2d76a5a`; MySQL `sfkilvrs_EmiAdmin_3dprinthub`, zero pending migrations.
- The dedicated gateway health check passes. The one-minute cron entry exists, but its log last advanced on 2026-11-29. Candidate source closes fd 3 in each detached child; actual recovery is pending GitHub-first release and a fresh cron-log observation.
- Last cPanel quota read after the two owner-requested old-backup removals: 1,934.36/2,000 MB used. A full source archive estimate is 17.1 MB and recent full MySQL dumps are about 4.1 MB; check current quota/headroom immediately before creating a rollback. Never skip `.env`, source, or full database backup verification to fit quota.
- Keep the newer verified rollback `20261110-144004-store-variant-rma`; do not clear `.trash` or delete additional backups as part of this phase.


## 2026-12-07 — Fresh quota evidence for A2U delivery correction
cPanel `StatsBar get_stats display=diskusage` now reports 1948/2000 MB (~52 MB headroom); the earlier 2020 MB reading was stale after cleanup. Keep the existing current rollback. The delivery-reconciliation runner performs a fresh 48 MiB allocate+fsync+remove probe after Git fetch, then requires the new source/env/MySQL rollback package to remain below 28 MiB with verified checksums. If either gate fails, stop before promotion/migration; do not delete the current rollback or active media/data to force the deploy.

### Deployment closeout — 2026-12-07
The guarded runner passed with a fresh 48 MiB quota probe. Verified rollback `/home/sfkilvrs/3dprinthub-deploy-backups/20261207-185959-phase50-a2u-delivery-reconcile` contains 21,290,128 bytes across source, protected environment and gzipped MySQL; checksums and archive integrity passed under the 28 MiB cap. GitHub release SHA `6f2ec56d876889279a6a60f3abec2b2d0b4f8d15` was fast-forwarded from exact baseline `c65aef33a2903c6f555a5a00cbe8684fc9130ce5`, migration 0030 applied, application checks passed with known warnings, and Passenger restarted. Live Admin order #1 reload confirms all seven stages completed. This supersedes the pending-deployment notes above for the delivered-order correction only.
## 2026-12-14 account quota recheck
- cPanel dashboard read showed 1.93 GB / 1.95 GB (99.04%); `df` on `/home/sfkilvrs` showed 44% filesystem use and does not report the cPanel account quota.
- After the initial cPanel Error-page navigation, the authenticated session was recovered. Current Tools statistics show 1.93 GB / 1.95 GB (99.05%); Disk Usage repeats rounded values and explicitly warns they may not reflect recent account changes. A direct unprivileged UAPI quota call failed because `setuid` is restricted; no secret/profile bypass was attempted.
- Preserved all rollback directories. Space was recovered only by hard-linking two verified byte-identical source rollback archives and gzip-archiving the stale 14.8 MB stderr log before truncating its existing writable path. See `docs/PATHS.md`.
- Recheck account quota with a fresh authoritative probe and require the deploy runner's exact reserve before any Host deploy; the current cPanel display is rounded/stale-capable and the recovery is estimated. Do not rely on `df` or directory apparent size. Payment deployment remains pending that quota gate.

## 2026-12-14 — Payment Admin hotfix quota gate
- Dedicated 3DPrintHub reverse route is healthy. Exact clean Host identity: `release/phase50-a2j-hero-20260915 @ ffacd85efb97a056d5065207e02b9afaf02b0c25`; preserve untracked `stderr.log.20261214.gz`.
- Fresh cPanel UAPI quota: 2,045,063,168 / 2,097,152,000 bytes used (~49.65 MiB nominal free); filesystem `df` is not account quota authority.
- Compared current same-phase A2U rollback snapshots: source and SQL checksums differ. Do not delete these, `.trash`, media, logs or other rollback evidence to force deployment.
- Payment Admin correction has no migration or DB write. Still require official quota plus real reserve and fresh verified rollback before GitHub promotion. Production remains unchanged.

## 2026-12-14 — Phase 50.A.3 guarded Store payment rollout
- Candidate runner: `scripts/host/phase50_a3_store_online_payment_deploy.sh`, invoked only through `D:\projects\.chatgpt-gateway\project-host.ps1 -Project 3dprinthub` after GitHub release-branch merge.
- Pinned baseline `ffacd85efb97a056d5065207e02b9afaf02b0c25`, Host branch `release/phase50-a2j-hero-20260915`, project root `/home/sfkilvrs/3dprinthub`, MySQL `sfkilvrs_EmiAdmin_3dprinthub`. It requires strict allowlisted ancestry and exactly Store.0044; it does not use another route or direct file transfer.
- Fresh UAPI nominal free reading during preparation: 52,088,832 bytes (~49.63 MiB). Runner must prove sequential real 48 and 32 MiB reservations, retain at least 16 MiB after full source/.env/MySQL rollback, and keep rollback package below 28 MiB. No backup cleanup is part of this phase.
- Before migration it verifies exact live payment/order states and keeps `PAYMENT_GATEWAY_ENABLED=False`, `ZARINPAL_SANDBOX=True`; after migration it verifies payment/order states unchanged, unique callback-token backfill, 13 Admin renders, public GETs, preserved stderr SHA and exact clean target SHA.
- No runner execution or Host/Production mutation has occurred yet. Local Python contract self-test and 47 Django regressions pass. Local Bash syntax was unavailable because WSL has no installed distro.

## 2026-12-14 — A3 Production rollout verified
- PR #82 merged at GitHub release commit `73087f04adff86a07aaaaf84c79cc0c357015227`; Host fast-forwarded from exact `ffacd85efb97a056d5065207e02b9afaf02b0c25` using the dedicated router and repository-owned runner.
- cPanel UAPI account quota: 51,367,936 bytes free after 48 MiB and 32 MiB real allocate/fsync/remove reserve probes and the completed rollback backup. Full rollback `/home/sfkilvrs/3dprinthub-deploy-backups/20261214-185639-phase50-a3-store-online-payment`, 21,317,527 bytes; source, `.env`, full MySQL hashes and gzip verification passed.
- `store.0044_storepayment_callback_token` applied; migration plan empty. Payment/order states remained 1 `awaiting_review` / 1 `payment_review`; global gateway remains disabled and Sandbox enabled. No credentials or financial values were exposed/changed.
- Post-migration runner rendered 13 Admin changelists HTTP 200; authenticated browser verified the three owner-reported finance routes and SiteSetting. Public Home/Store returned HTTP 200. Only preserved untracked artifact is `stderr.log.20261214.gz` with its verified SHA unchanged.
- After deploy, an additional real 16 MiB allocate/fsync/remove probe passed. cPanel UAPI reported 51,367,936 bytes free both before and after the operation/backup; because this counter did not move as expected, retain the successful real reserve evidence and do not infer precise available space from that UAPI value alone.
- Sandbox UAT is pending Merchant ID, which is not configured. The owner later explicitly selected the encrypted/masked Admin page as the credential-entry channel; the earlier instruction against Admin entry is superseded. No credential has yet been entered because PR #84 is not deployed. No live charges/refunds were run.
## 2026-12-15 — Fresh payment candidate quota gate
- Dedicated bridge health and read-only identity passed: `sfkilvrs@nphost4.parsblog.com`, `/home/sfkilvrs/3dprinthub`, branch `release/phase50-a2j-hero-20260915`, runtime `73087f04adff86a07aaaaf84c79cc0c357015227`.
- Quota UAPI returned 2,067,955,712 / 2,097,152,000 bytes used (29,196,288 bytes, ~27.84 MiB free), below the payment deployment runner's 32/48 MiB real reserve gates. No deployment, cleanup, backup deletion, database query/write, or Production change was attempted.
- Preserve the untracked Host artifact `stderr.log.20261214.gz`. Resolve capacity using approved quota expansion/retention policy, then re-run the guarded runner's fresh probes and rollback verification; do not delete retained backups to force a release.

## 2026-12-15 — Payment schema successor (not deployed)
Candidate PR #84 adds additive `website.0032_payment_attempt_gateway_snapshot` and `store.0045_payment_attempt_gateway_snapshot`. These store encrypted per-attempt gateway credentials/environment for callback Verify. Host remains on prior runtime; deployment is prohibited until fresh cPanel quota and verified rollback meet the documented reserve. Do not copy Merchant ID into source or `.env`; owner entry is through Admin after rollout.

## 2026-12-15 — Fresh Host read-only refresh
The dedicated project router health passed. Exact identity remains `sfkilvrs@nphost4.parsblog.com`, `/home/sfkilvrs/3dprinthub`, release branch `release/phase50-a2j-hero-20260915`, HEAD `73087f04adff86a07aaaaf84c79cc0c357015227`; tracked worktree is clean and `stderr.log.20261214.gz` remains untracked/preserved. Fresh StatsBar reports 1972/2000 MB; exact Quota UAPI reports 2,067,972,096/2,097,152,000 bytes used, 29,179,904 bytes free (~27.82 MiB). Website migrations through 0030 and Store through 0044 are applied. `phase30_payment_audit=OK`; gateway_ready=0, paid/pending/failed gateway payments=0, ledger integrity counters=0, global gateway disabled and Sandbox enabled. No Host state was changed. Free space remains below the candidate's 32/48 MiB reserves.
## 2026-12-15 — Payment Admin rollout gate refresh
- Dedicated route Health and read-only Host identity pass: `/home/sfkilvrs/3dprinthub`, `release/phase50-a2j-hero-20260915 @ 73087f04adff86a07aaaaf84c79cc0c357015227`; preserve untracked `stderr.log.20261214.gz`.
- A new quota read is unverified. HTTPS to cPanel loopback failed certificate hostname validation; `uapi --user=sfkilvrs` failed because the operator is not privileged to setuid. Do not disable TLS validation or infer free space from filesystem `df`. Previous exact quota evidence was ~27.8 MiB free, below payment deployment reserve.
- Retry only through a valid authenticated cPanel/read-only method on the dedicated project route. Do not prune retained rollback backups, deploy or apply migrations until exact quota and rollback gates pass.
