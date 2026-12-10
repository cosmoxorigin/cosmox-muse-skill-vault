# Google Antigravity podcast to viral Shorts

Turn a long podcast or video into viral Shorts with Google Antigravity: build a tool that downloads the full video, finds the best moments, clips them, and adds voiceover and captions in Hindi or English. This method comes from the 75 minute "Google Antigravity: Long Podcasts Into Viral Shorts" live session by Shailendra Soni. The full transcript sits beside this file as transcript_fixed.txt, with timestamps in transcript_fixed_timestamped.txt. The summary is in SUMMARY.md in the same folder.

## When to use it

- The user wants to turn long podcasts or long videos into Shorts without editing each clip by hand.

- The user asks how Google Antigravity can clip videos, add voiceover, or add captions.

- The user wants the podcast-to-Shorts workflow: download, best moments, clipping, voiceover, captions, upload.

- The user asks about voice cloning for narration or text-to-speech inside an Antigravity-built tool.

## Set up Antigravity first

- Install Google Antigravity from the app store or by direct download, and let Antigravity download what it needs itself when it offers to.

- Add a Gemini API key, and keep a payment method or card on file for it, because the video says Gemini asks for a card before the key works.

- Link the project to GitHub so the work stays saved, and pick public or private for the project.

- Keep API keys and personal data in a separate safe place, because the video warns that exposed keys let others use your API.

## Prompting is the real work

- Treat prompting as the main skill, because the creator says the whole game is prompting.

- Ask Gemini to write the script first, then ask it to build the video or the tool from that script.

- Expect a bad prompt to give a bad output, so fix the prompt instead of fixing the video by hand.

- Know that the exact prompt text is not spoken clearly in the video, so there is no verbatim prompt to copy from the transcript.

## How the podcast-to-Shorts tool works

- Give the tool the long podcast or video, and let the tool download the full video itself instead of downloading it by hand.

- Let the tool analyse the video and keep only the main part, meaning the best moments, and drop the rest.

- Let the tool clip that main part into a finished Short, and let it save the finished clip into a folder.

- Expect clips around 48 seconds in the example shown in the video.

- Add voiceover and captions in the language you want, Hindi or English, because the tool does the full voiceover and captions through APIs.

- Use text-to-speech and voice cloning for the narration, because the tool clones a voice and speaks the narration with it.

- Upload the finished Short to YouTube yourself, because the upload step is manual and the video shows no auto-upload.

## Scale and output

- Expect the creator's claim of 10 to 20 videos in 2 to 3 hours, and treat it as unverified, because the video shows no analytics or proof for it.

- Check each clip before uploading, because the workflow is automated and a bad clip can go out unnoticed.

## Viral hook videos

- Know that the creator suggests replicating viral hook videos, and says those videos are license-based or public domain.

- Check the license of any video yourself before replicating it, because the license claim in the transcript is garbled and cannot be verified from the audio.

- Never assume a viral video is free to reuse, because reused content can get a strike on Shorts.

## Servers and cost

- Expect voice cloning and rendering to need a server, because free tiers run slow.

- Note the VPS mentioned in the video at 18 dollars for 6 things with 12 GB RAM, and check the current price before buying, because that price is from the time of the video.

- Note that bulk image generation costs about 1 dollar per something in the video, but the figure is garbled in the transcript, so verify the rate yourself before budgeting.

## What the creator claims

- The 10 to 20 videos in 2 to 3 hours figure is the creator's own claim, with no proof shown in the audio.

- The earning figures of 2, 2.50 and 4 dollars heard around 71 minutes are garbled, and it is unclear what they are per, so treat them as unverified and not as income guidance.

- The claim that Asian-country audiences watch more is the creator's own observation, and the sentence is garbled, so do not use it for targeting decisions.

- The claim that viral hook videos are license-based or public domain is garbled in the transcript, so verify every license yourself.

- The creator shows no channel analytics or earnings proof in the audio, so no result in this skill is a verified outcome.

## Checklist

- Antigravity installed.

- Gemini API key added, with a payment method on file.

- Project linked to GitHub, public or private chosen.

- API keys stored separately from personal data.

- Prompt written: script first, then build.

- Long video given to the tool, full download done by the tool.

- Best moments kept, rest dropped, clip made and saved to a folder.

- Voiceover and captions added in Hindi or English.

- Clip checked by hand before upload.

- Short uploaded to YouTube manually.

## Mistakes the video warns about

- Writing a weak prompt and then blaming the tool for a weak video.

- Reusing a viral video without checking its license.

- Leaving API keys where others can use them.

- Trusting the 10 to 20 videos claim or the earning figures without proof.

- Uploading an automated clip without watching it first.

## What the video does not show

- The exact prompt text is not spoken clearly, so there is no prompt to copy from the transcript.

- Titles, thumbnails, hashtags, descriptions, best upload time, and how many Shorts a day are never covered.

- Retention and the Shorts algorithm are not covered.

- The exact clicks inside Antigravity are not listed, because this is a live demo with audience questions, not a step-by-step tutorial.

- The creator's own channel results are not shown in the audio, so the method has no verified proof inside the video.

- Large parts of the transcript are looped or garbled by the speech-to-text run, so some minutes of the session could not be recovered at all.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Google Antigravity](https://antigravity.google/) for the download and docs.

- [YouTube Studio](https://studio.youtube.com/) for uploads.

- [GitHub](https://github.com/) for linking and saving Antigravity projects.
