# Security policy

## Reporting a vulnerability

Please report security problems privately through GitHub: open the repository's **Security** tab and choose **Report a vulnerability**. Don't open a public issue for them.

Include what you found, how to reproduce it, and which version you used (release name or commit). You'll get a reply as soon as possible, normally within a week.

Only the latest release and `main` receive fixes.

## How nTwitch handles your data

- **Chat token.** When you log in to chat, the token is stored in your operating system's credential store (Windows Credential Manager, macOS Keychain or the Secret Service on Linux). If none is available, it is kept in `~/.twitch-terminal-config.json`, readable only by your user on macOS and Linux, and nTwitch tells you so.
- **Network.** Chat connects to `irc.chat.twitch.tv` over TLS with certificate verification. Video comes from Twitch through Streamlink. nTwitch has no telemetry and doesn't contact any other server, except the package installers (pip, winget, Homebrew or your Linux package manager) on first run.
- **Logs.** Nothing is logged unless you pass `--debug`. The debug log never contains the token.
- **Chat content.** Messages are shown as plain text with control characters removed, so a chat message can't inject terminal escape sequences or UI markup.

The token comes from [twitchtokengenerator.com](https://twitchtokengenerator.com/), a third-party site, because Twitch requires every app that logs in users to register its own client ID. You can revoke it at any time under *Connections* in your Twitch settings.
