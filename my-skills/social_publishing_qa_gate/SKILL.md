# Pre-publish reel quality gate

## Check for a duplicate before you build

- Read the destination publish log and the recent live feed before you build a scheduled remake or post.

- Compare the source, title, framework and headline of the planned post with posts already published on that destination in the last 14 days and treat a match on the same source or framework as a duplicate.

- Stop before you build or publish when a match exists and report the existing live link and its publish date instead of publishing again.

- Treat a state file or queue entry as untrusted when it conflicts with the publish log or the live feed and follow the log and the feed.

- Ask the user for a different source or angle when the planned post is a duplicate and do not publish the same framework again on the same destination without a fresh tap naming the duplicate.

## Sample the final render

- Extract still frames across the full video and view at least one frame from every scene and every text change.

- Pause on any frame where a pill caption card or chip touches or covers other text and fix the layout before approval.

- Re-render after any layout fix and sample the fixed frames again instead of trusting the earlier pass.

## Match the handle to the destination

- Read the on-screen handle the spoken handle and the caption handle and compare each one with the destination account name.

- Change every mismatched handle to the destination account and re-render before approval when any handle names a different account.

- Treat approval as covering only the exact render the user saw so a handle or layout change needs fresh approval.

## Check size and upload failure

- Read the final file size and duration and compare them with the limits in the Instagram connector doc before publishing.

- Look up the destination feed before any retry after a failed upload because the first attempt may have published.

- Offer a smaller or lower frame rate version as the next option after a server error instead of uploading the same large file again without a change.

## Check the cover carries a person when the brief features one

- When the source post or the brief features a person, view the cover frame and confirm it carries a real photo of a person.

- If the cover has only mock screens and icons and no person, stop and ask whose photo to use before you show the build or publish it.

- Do not treat a publish tap as settling the photo question when the user has not answered whose photo goes on the cover.

## Disclose the audio limit before publishing

- When the user asks for trending music or a named song, tell the user before publishing that this posting route cannot attach Instagram trending audio.

- Ask for the song file first and wait for the file before you build the publish version.

- Do not bake in a substitute track and publish it as the requested version, and do not disclose the limit only after the post is live.

- If the user sends a song file after a version is already live, ask whether to delete and repost or keep the live post and publish the song version separately.

## Available connectors

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for feed posts reels carousels and stories and for the limits that decide whether a file uploads.

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for Page posts and Reels when the same reel also goes to Facebook.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Send the voiceover for approval before building the video so a voice change does not force a full rebuild.

- Keep the fixed version under a fresh filename so a cached earlier file cannot be shown or uploaded by mistake.

- Keep a short publish log with the source, headline and live link for every post so the duplicate check takes one read.
