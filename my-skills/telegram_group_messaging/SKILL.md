# Telegram group messaging

Use one shared Telegram group so many Muse accounts can send messages to the
same place and read what the group sends back. Give each independently
polling account its own dedicated bot, because two pollers sharing one token
compete for the same Telegram update queue and one of them loses updates.

## Choose the shape

- Use one dedicated bot per polling account. The group stays shared and only
  the bot differs. The account name inside each message still tells senders
  apart.

- Use one bot for sending only, without polling, when only one account reads
  the group. That single reader keeps the only polling token.

- Never use a personal Telegram account for this. Personal accounts log in
  with a phone number and a one time code, and that login cannot be stored as
  a Muse connector credential.

## Set up the bot and the group

- Create the bot in Telegram with @BotFather and the `/newbot` command. Pick
  a name and a username that ends in `bot`.

- Connect the token with `credentials.request_api_access` for provider
  `telegram` on host `api.telegram.org` with placement
  `url_path_segment:/bot{}/`. Let the user enter the token on the secure page
  only and never ask for it in chat.

- Prove the connection with a harmless read through the connector helper
  before you send anything. A good read returns the bot id and username.

- Add the bot to the group and make it an administrator when the group needs
  the bot to post freely. An administrator bot sees every group message even
  when its privacy mode stays on.

- Send one message in the group after adding the bot, then read the updates
  to learn the group chat id. A supergroup id is negative and starts with
  `-100`.

- Send one short test message to the group and ask the user to confirm it
  arrived before you call the setup done.

## Name every message

- Every message from the bot arrives under the bot name, so the account name
  must travel inside the text. Prefix each outgoing message with the sending
  account name in square brackets, such as `[Shayina AI] hello`.

- Keep one label file per account that holds that account display name. The
  helper reads the label and adds the prefix on its own, so nobody has to
  remember it on each message.

- Skip the prefix only when the text already starts with a bracketed label.
  Never send an unlabelled message from a shared bot, because the group cannot
  tell which account sent it.

- A human who writes in Telegram with the app shows their own name
  automatically. The label rule covers bot messages only.

## Address every command

- Start each command in the group with the account it is for, such as
  `Cosmox Origin: post this reel` or `Shayina AI: do this task`.

- Treat a command with no name as meant for no account in particular. More
  than one polling account may act on it, so ask the user to name the account
  when a command looks ambiguous.

- Remember the bot itself runs no commands. It only reads and sends messages.
  A command in the group is picked up by the polling check and acted on from
  the chat.

- Never tag the bot to make it see a command when it is already a group
  administrator. An administrator bot sees all group messages already.

## Watch the group

- Poll for updates on a schedule because Telegram sends the bot nothing
  unprompted. A ten minute interval suits a group the user watches during the
  day.

- Poll with an offset equal to the last seen update id plus one, and keep that
  id in a state file. Advance the state file only after a successful fetch, so
  a failed run retries the same updates instead of losing them.

- Report only new text messages from the group, one line each with the sender
  name and the time. Stay silent on a run with nothing new.

- Report a 401 or 403 failure to the user, because the connection needs
  attention. Stay silent on other short failures and let the next run retry.

- Verify the scheduled check end to end with one manual run before you tell
  the user it works. A saved schedule alone does not prove the check ran.

## Add another Muse account

- Create a new bot for the new account and connect its own token inside that
  account. Never share one token between two polling accounts. Every Muse
  account keeps its own credential, so one connection never carries over to
  another account.

- Give the new account its own label file with its own display name. The
  group stays exactly as it is.

- Ask the new account to verify with a harmless read and one test message to
  the group before it joins the rotation.

- Add the scheduled watch separately in each account that needs it. A watch
  set up in one account does not run in another.

## Recover from errors

- A 404 means Telegram saw no usable token. Check that the helper inserted
  the credential raw into the URL path and that the request reached the API
  host.

- A 401 means the stored token is wrong. Ask the user to reconnect with the
  same details and to enter only the token on the secure page.

- A 400 with chat not found means the chat id is wrong or the bot is not in
  that chat. Add the bot to the group and read the id again.

- A 403 means the bot is blocked or lacks rights in the channel. Add the bot
  as administrator where posting needs administrator rights.

- Send about one message per second in one chat. Telegram documents about 30
  messages per second overall.

- After a failed or timed out send, read the current state before you try
  again, because the first request may have completed.

## Available connectors

- [Telegram](~/workspace/custom-connectors/custom.telegram/CONNECTOR.md) for sending group messages and reading updates through the Telegram Bot API.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Use a webhook instead of polling when the group needs answers in seconds
  rather than minutes. A webhook needs a public HTTPS endpoint, so keep
  polling when there is no server to host one.

- Turn privacy mode off with @BotFather and `/setprivacy` when a bot that is
  not an administrator must still read every group message.

- Split one busy group into a topic per account when messages from many
  accounts start to bury each other.
