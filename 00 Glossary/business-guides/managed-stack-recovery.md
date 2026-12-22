# Managed stack recovery: Supabase, Vercel, Cloudflare, GitHub

Use when: you need to know what each vendor can restore, what you must back up yourself, and how to prove a restore works.
Not for: self-hosted servers, or business planning without a technical cause (use business-continuity-plan.md).
Checked: 2026-12-22

Limits change. Open the linked page before you rely on a number. "Page date" is the vendor's own date. "Undated" means the page shows none, so use the read date, 2026-12-22.

## Steps

1. List every project, database, bucket, domain and repository. Note the plan of each one.
2. Find each item in the tables below. Mark it "vendor restores" or "we must back up".
3. Set two targets per item: how much data you can lose, and how long you can be down.
4. Build your own copies for every "we must back up" item. Keep them outside that vendor's account.
5. Save recovery codes and add a second owner on every account.
6. Run the restore drill. A backup you have not restored is not proven.

Do not rely only on the vendor's file versions or deleted-file recovery. Keep an independent copy elsewhere ([UK NCSC](https://www.ncsc.gov.uk/collection/using-online-services-safely/back-up-critical-data)).

## The gaps that hurt most

| Gap | Effect |
|---|---|
| Supabase Free has no automatic backups | No vendor copy to restore |
| Supabase database backups leave out Storage files | Rows come back, files do not |
| Deleting a Supabase project deletes its backups | Off-site copy is the only way back |
| R2 deletes are irreversible | Durability does not protect you from your own delete |
| Workers KV docs describe no restore | Treat KV as a cache, or export it |
| Secret values cannot be read back on several platforms | Rebuild stalls without your own vault |
| GitHub Support will not bypass lost 2FA | The account can be lost for good |

## Supabase

| Item | Free | Pro | Team | Enterprise | Source and page date |
|---|---|---|---|---|---|
| Automatic daily backup | Not included | Last 7 days | Last 14 days | Up to 30 days | [Backups](https://supabase.com/docs/guides/platform/backups), [Pricing](https://supabase.com/pricing), 2026-11-12; pricing undated |
| Point-in-time recovery (PITR) | No | Paid add-on | Paid add-on | Paid add-on | [Backups](https://supabase.com/docs/guides/platform/backups), 2026-11-12 |
| Restore to a new project | No | Yes, needs physical backups | Same | Same | [Clone project](https://supabase.com/docs/guides/platform/clone-project), 2026-11-23 |
| Pause for inactivity | After low activity over 7 days | No | No | No | [Pausing](https://supabase.com/docs/guides/platform/free-project-pausing), 2026-09-22 |

- PITR costs about $100, $200 or $400 a month for 7, 14 or 28 days of history. Worst-case data loss is two minutes. Turning it on replaces daily backups ([Backups](https://supabase.com/docs/guides/platform/backups), 2026-11-12).
- Projects on Postgres 15.8.1.079 or newer use physical backups by default. The docs say these can be restored but not downloaded. For an off-site copy, run `supabase db dump` or `pg_dump` yourself ([Backups](https://supabase.com/docs/guides/platform/backups), 2026-11-12).
- PITR is not covered by the spend cap ([PITR usage](https://supabase.com/docs/guides/platform/manage-your-usage/point-in-time-recovery), 2026-10-23).
- An in-place PITR restore replaces the current data. Restore to a new project first if you need to keep it. The project is offline during an in-place restore. Bigger databases take longer ([Backups](https://supabase.com/docs/guides/platform/backups), 2026-11-12).
- A paused Free project can be resumed for up to 1 year ([Pausing](https://supabase.com/docs/guides/platform/free-project-pausing), 2026-09-22).

**Not in a database backup, or not carried to a new project:**

| Missing | What to do | Source |
|---|---|---|
| Storage files (only metadata is saved) | Copy buckets to another provider on a schedule | [Backups](https://supabase.com/docs/guides/platform/backups) |
| Passwords of custom database roles, in daily backups | Reset them after a restore | [Backups](https://supabase.com/docs/guides/platform/backups) |
| Edge Functions, Auth settings, API keys, Realtime settings | Keep code and settings in Git; list settings in a runbook | [Clone project](https://supabase.com/docs/guides/platform/clone-project) |
| Encryption root key, in a manual dump and restore | Copy the key while the old project is still active, or Vault data stays unreadable | [Backup and restore](https://supabase.com/docs/guides/platform/migrating-within-supabase/backup-restore) |

Warnings:
- Project deletion cannot be undone. It removes the database, files, functions and backups ([Delete project](https://supabase.com/docs/guides/platform/delete-project), 2026-11-23).
- A restore to a new project starts `pg_cron` and `pg_net` jobs at once. They could send real messages or webhooks. Use a logical restore if you must inspect jobs first ([Clone project](https://supabase.com/docs/guides/platform/clone-project), 2026-11-23).

## Vercel

| Item | Hobby | Pro | Enterprise | Source and page date |
|---|---|---|---|---|
| Instant Rollback target | Previous production deployment only | Any eligible past production deployment | Same as Pro | [Rollback](https://vercel.com/docs/instant-rollback), 2026-12-04 |
| Default production deployment retention | 30 days | 30 days | 1 year | [Retention](https://vercel.com/docs/deployment-retention), 2026-11-09 |
| Ready production deployments kept regardless | Last 3 | Last 20 | Last 20 | [Retention](https://vercel.com/docs/deployment-retention), 2026-11-09 |
| Global Config (formerly Edge Config) backups | 7 days | 90 days | 365 days | [Limits](https://vercel.com/docs/global-config/global-config-limits), 2026-12-05 |

- Vercel takes platform backups every two hours and keeps them 30 days. Customers cannot use them ([Compliance](https://vercel.com/docs/security/compliance), 2026-11-20).
- A deployment deleted at 30 days old or more can be restored for 30 more days. Younger ones get less time, down to 1 day ([Retention](https://vercel.com/docs/deployment-retention), 2026-11-09).
- Rollback reuses the old build. It does not apply newer environment variables. It also stops new pushes going live until you undo it ([Rollback](https://vercel.com/docs/instant-rollback), 2026-12-04).
- Rollback does not reverse database changes. Plan those separately.
- Secret variables are write-only after saving ([Environment variables](https://vercel.com/docs/environment-variables/sensitive-environment-variables), 2026-10-08). Keep the values in your own vault.
- Deleting a project also deletes its deployments, domains, variables and settings. It cannot be undone ([Projects](https://vercel.com/docs/projects/managing-projects), 2026-12-15).
- Vercel Postgres is no longer offered. Databases come from Marketplace providers, so check that provider's backup rules ([Postgres](https://vercel.com/docs/postgres), 2026-01-13).
- DNS: the CLI page lists `vercel dns list` and `import`, but no export command ([CLI](https://vercel.com/docs/cli/dns), 2026-12-14). Save the list output.
- Vercel Blob: deleting a file, or emptying a store, is permanent ([Manage Blob storage](https://vercel.com/docs/vercel-blob/manage-blob-storage), 2026-12-14). A store can also be blocked when it reaches a plan limit ([Blocked store](https://vercel.com/docs/vercel-blob/blocked-store), 2025-03-04). Keep your own copy.

## Cloudflare

| Item | What you can restore | Limit | Source and page date |
|---|---|---|---|
| Workers code | Roll back to an earlier version | 100 most recent versions; older ones go after 30 days | [Rollbacks](https://developers.cloudflare.com/workers/versions-and-deployments/rollbacks/), 2026-11-19; [Versions](https://developers.cloudflare.com/workers/versions-and-deployments/), 2026-11-28 |
| D1 data | Any minute, always on, no extra cost | 7 days Free, 30 days Workers Paid | [Time Travel](https://developers.cloudflare.com/d1/reference/time-travel/), 2026-12-08 |
| Deleted D1 database | Undelete by API or `cf d1 undelete` | Within 7 days of deletion | [Changelog](https://developers.cloudflare.com/changelog/post/2026-10-23-undelete-seven-day-window/), 2026-10-23 |
| R2 | Nothing after a delete | Deletes are irreversible | [Delete objects](https://developers.cloudflare.com/r2/objects/delete-objects/), 2026-12-08 |
| KV | No restore described in the docs | Export it yourself | [KV docs, full text](https://developers.cloudflare.com/kv/llms-full.txt), read 2026-12-22 |
| DNS zone | Re-add a removed domain | Purged 7 days after deletion; settings then not expected back. Re-adding assigns new nameservers, so update the registrar | [Domain status](https://developers.cloudflare.com/dns/zone-setups/reference/domain-status/), 2026-04-21 |

- A Worker rollback does not change connected data in D1, KV or R2. It is blocked if a bound R2 bucket, KV namespace or queue is gone, or if a Durable Object class was changed in between ([Rollbacks](https://developers.cloudflare.com/workers/versions-and-deployments/rollbacks/), 2026-11-19).
- A D1 restore overwrites the database in place. Save the bookmark it returns, because that is your undo ([Time Travel](https://developers.cloudflare.com/d1/reference/time-travel/), 2026-12-08).
- For D1 history beyond 30 days, run `wrangler d1 export` on a schedule ([Import and export](https://developers.cloudflare.com/d1/best-practices/import-export-data/), 2026-12-08).
- After a D1 undelete, Time Travel cannot go back to a point before the undelete ([D1 CLI commands](https://developers.cloudflare.com/d1/cli-commands/), read 2026-12-22). Record each database ID now, because undelete needs it.
- R2 is designed for eleven nines of durability, but that does not cover accidental deletes. Use bucket locks and narrow API tokens ([Durability](https://developers.cloudflare.com/r2/reference/durability/), 2026-04-21).
- R2's S3 API marks bucket versioning as not supported ([S3 API](https://developers.cloudflare.com/r2/api/s3/api/), 2026-11-10).
- Worker secret values are hidden in Wrangler and the dashboard once set ([Secrets](https://developers.cloudflare.com/workers/configuration/secrets/), 2026-12-22).
- Export DNS records from the dashboard or API ([Import and export records](https://developers.cloudflare.com/dns/manage-dns-records/how-to/import-and-export/), 2026-04-16). Also record page rules, redirects and firewall rules, which are not DNS records.

## GitHub

GitHub doc pages below show no date. All were read on 2026-12-22.

| Item | What you can restore | Limit |
|---|---|---|
| Deleted repository | Self-service restore, without team permissions | [Within 90 days](https://docs.github.com/en/repositories/creating-and-managing-repositories/restoring-a-deleted-repository), unless it is in a fork network that still has other repositories |
| Code and history | Your own mirror clone | `git clone --mirror`, plus `git lfs fetch --all` for large files ([Backing up](https://docs.github.com/en/repositories/archiving-a-github-repository/backing-up-a-repository)) |
| Wiki | Your own clone | It is a separate Git repository ([Backing up](https://docs.github.com/en/repositories/archiving-a-github-repository/backing-up-a-repository)) |
| Selected metadata | Archive only | Migration archives omit LFS objects, discussions and packages, and have no supported restore ([Backing up](https://docs.github.com/en/repositories/archiving-a-github-repository/backing-up-a-repository)) |
| Actions logs, artifacts and runs; checks and commit statuses | Nothing after expiry | [90 days by default](https://docs.github.com/en/organizations/managing-organization-settings/configuring-the-retention-period-for-github-actions-artifacts-and-logs-in-your-organization); up to 90 for public and 400 for private repositories. Runs, checks and commit statuses joined this limit on 1 October 2026 |
| Actions secrets | Names only | The API lists secrets [without their values](https://docs.github.com/en/rest/actions/secrets) |

## Account lockout

| Vendor | If you lose the second factor | Prepare now |
|---|---|---|
| Supabase | Use one of 10 recovery codes or a second authenticator; otherwise [email support](https://supabase.com/kb/troubleshooting/lost-accessforgot-the-mfa-device-nAPT-7) from the sign-in address (page 2026-11-18) | Second authenticator, stored codes |
| Vercel | Passkey, recovery code, or account recovery. All users must have an authenticator app by [20 January 2027](https://vercel.com/docs/two-factor-authentication) (page 2026-11-08) | Set it up before the deadline; keep [two owners](https://vercel.com/docs/rbac/managing-team-members) |
| Cloudflare | Backup code, or [device, billing or domain checks](https://developers.cloudflare.com/fundamentals/user-profiles/account-recovery/) (page 2026-12-11). Device review takes 3 to 5 days | Keep access to the sign-in email; second Super Administrator |
| GitHub | [Recovery code, passkey, security key](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/recovering-your-account-if-you-lose-your-2fa-credentials), or a request using a verified device, SSH key or token (reviewed within 3 business days). With none, [access is lost for good](https://docs.github.com/en/site-policy/other-site-policies/github-account-recovery-policy) | [At least two owners](https://docs.github.com/en/organizations/managing-peoples-access-to-your-organization-with-roles/maintaining-ownership-continuity-for-your-organization) per organization |

Do not put all sign-in emails on a domain whose DNS sits in the account you may be locked out of.

## Restore-drill checklist

Suggested rhythm: every quarter, and after any large schema or platform change. This is our advice, not a vendor rule.

- [ ] Use a separate test project. Never drill on production.
- [ ] Block outgoing email, payments and webhooks first.
- [ ] Write down the start time and the restore point.
- [ ] Restore the database. Compare row counts and the newest record with production.
- [ ] Restore stored files. Open five at random.
- [ ] Redeploy code from the mirror clone, not from the vendor's copy.
- [ ] Load every secret from your vault. Note any that are missing.
- [ ] Sign in as a test user. Complete one key task from start to finish.
- [ ] Import the DNS export into a test zone, or compare it line by line.
- [ ] Sign in with a recovery code on one account, then generate and store a new set.
- [ ] Write down the finish time and data lost. Compare both with your targets.
- [ ] Log each gap with an owner and a date. Delete the test project and its personal data.

## Sources

Page dates, where the vendor shows one, are next to each link above. All pages were read on 2026-12-22.
- Supabase (2026-11-12 and 2026-11-23): https://supabase.com/docs/guides/platform/backups and https://supabase.com/docs/guides/platform/clone-project
- Vercel (2026-11-09 and 2026-11-20): https://vercel.com/docs/deployment-retention and https://vercel.com/docs/security/compliance
- Cloudflare (2026-12-08 and 2026-11-19): https://developers.cloudflare.com/d1/reference/time-travel/ and https://developers.cloudflare.com/workers/versions-and-deployments/rollbacks/
- GitHub (undated): https://docs.github.com/en/repositories/archiving-a-github-repository/backing-up-a-repository
- UK NCSC, cloud backup advice (2024-01-11): https://www.ncsc.gov.uk/collection/using-online-services-safely/back-up-critical-data
