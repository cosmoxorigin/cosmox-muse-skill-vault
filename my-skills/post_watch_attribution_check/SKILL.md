# Post-watch attribution check before asking about a new post

## Match a new feed post against your own recent work

- Read your same-day remake and publish records before you ask the user about a new post on an account you manage.

- Compare the post headline and source with the remake source and title in those records and treat a headline or source match as your own post.

- Compare the live post link with the links in your publish reports and treat a matching link as your own post even when the headline wording differs.

- Check the scheduled job logs for the same day when the records are unclear and do not ask the user until that check is done.

## Verify a suspected miss on the live feed before you report it

- Open the destination feed and search for the remake title or source before you report a scheduled remake or post as missed or failed.

- Treat a live link for that remake as a success and report it with the link instead of reporting a failure.

- Do not start a duplicate re-run until the live feed check shows the post is absent.

## Report your own post without asking

- Report a matched post as your own remake or publish in plain language and name the source and the live link.

- Ask the user about a new post only when no same-day record, link, or job log matches it.

- When you ask, say what you already checked so the user can see the post was not in your records.

## Available connectors

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for the feed posts and for the limits that decide whether a file uploads.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Keep a short same-day publish log with the source, headline, and live link for every scheduled post so the match check takes one read.

- Compare the cover image or first slide as well when two posts share a similar headline.
