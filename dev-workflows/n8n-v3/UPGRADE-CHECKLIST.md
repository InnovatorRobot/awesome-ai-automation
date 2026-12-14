# Upgrading n8n 2.x → 3.x

A conservative checklist based on n8n's official upgrade guidance. Budget 1–2 hours for a small instance.

## 1. Prepare (on 2.x)

- [ ] Update to the **latest 2.x** release (the Migration Report needs 2.39 or later). Still on 1.x? Upgrade to 2.x first – there is no direct v1 → v3 path.
- [ ] Open **Settings → Migration Report**.
- [ ] Fix every flagged item, or mark it *won't fix* if you accept the risk. Pay special attention to:
  - AI Agent nodes below version 2 and older agent modes (no automatic migration)
  - AI Transform nodes (must be migrated before upgrading)
  - Any removed node types used by active workflows
- [ ] If you auto-update containers, pin your current 2.x tag so nothing jumps to v3 early.

## 2. Back up

- [ ] Stop the container and back up the data volume (or your Postgres database).
- [ ] Save `N8N_ENCRYPTION_KEY` somewhere safe – the backup is useless without it.
- [ ] Note your current image tag so you can roll back by restoring the backup.

## 3. Test

- [ ] Restore the backup into a **staging** instance and upgrade it to the pinned v3 tag.
- [ ] Open each active workflow; run the ones that touch money, customers or production systems manually.
- [ ] Check webhooks, OAuth credentials and any embedded pages (the new default Content Security Policy can block some).

## 4. Upgrade production

- [ ] Change the image tag in `docker-compose.yml`, then `docker compose pull && docker compose up -d`.
- [ ] Watch executions for the first day; keep the backup until you're confident.

Official guides: [breaking changes](https://docs.n8n.io/changelog/v30-breaking-changes) · [migration tool](https://docs.n8n.io/changelog/v30-migration-tool)
