# Instagram linked-account check before auto-posts

## Check the destination before you build

- Read the linked Instagram account list before you build a scheduled reel or post.

- Check the destination account by itself and confirm it appears in the linked list.

- Treat a query scoped to one account as evidence about that account only and never infer that another account is missing from it.

- Treat a missing destination as unlinked and stop before you spend time building its content.

## Recheck a transient auth failure once

- Recheck the linked list once when the first check reports an auth or sign-in error.

- Treat the destination as linked when the recheck shows it in the list and the earlier error is gone.

- Treat the destination as unlinked only when the recheck still shows it missing or still reports the sign-in error.

## Skip the build and report the unlink loudly

- Skip the build for an unlinked destination and do not retry the publish silently.

- Report the miss in the same run in plain language that names the destination and the slot.

- Tell the user that the account must be relinked in Meta Accounts Center from their phone and that the job retries automatically once it is fixed.

- Carry the unlinked destination forward in the daily summary until it is linked again so later slots do not fail quietly.

## Available connectors

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for the linked accounts and for the limits that decide whether a file uploads.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Check all of the day's destinations in one pass each morning so one unlink is found before the first slot instead of at each slot.

- Keep a short list of the destinations each scheduled job serves so the check names the right account every time.
