# nTwitch

[![tests](https://github.com/nDustyWind/nTwitch/actions/workflows/test.yml/badge.svg)](https://github.com/nDustyWind/nTwitch/actions/workflows/test.yml)
[![latest release](https://img.shields.io/github/v/release/nDustyWind/nTwitch)](https://github.com/nDustyWind/nTwitch/releases/latest)
[![license: MIT](https://img.shields.io/github/license/nDustyWind/nTwitch)](LICENSE)

Watch Twitch streams in VLC and follow their chat in your terminal.

![The nTwitch channel picker](docs/images/channel-picker.png)

Pick up to four channels. Each one opens in its own VLC window, and their chats appear side by side in the terminal. You can record a stream, save a clip of the last few minutes, and chat if you log in. Video comes through [Streamlink](https://streamlink.github.io/), which filters out Twitch's embedded ads (the video pauses during an ad break instead of playing it).

nTwitch runs on Windows, macOS and Linux. On first launch it installs whatever is missing (VLC, Streamlink and ffmpeg) for you.

## Install

### Windows: download the app

1. Download `nTwitch.exe` from the [latest release](https://github.com/nDustyWind/nTwitch/releases/latest).
2. Run it. Windows may warn that the app is from an unknown publisher, because it isn't code-signed. Click **More info > Run anyway**.

The first launch installs VLC, Streamlink and ffmpeg with `winget`. Accept the permission (UAC) prompt if one appears. Python isn't needed.

### Any platform: run from source

Download the source ([zip](https://github.com/nDustyWind/nTwitch/archive/refs/heads/main.zip), or `git clone https://github.com/nDustyWind/nTwitch.git`) and start the launcher:

- **Windows:** double-click `nTwitch.bat`
- **macOS / Linux:** run `sh nTwitch.sh` in a terminal

The first run creates a private Python environment in the `.venv` folder, installs the Python packages nTwitch needs, and then installs VLC, Streamlink and ffmpeg:

| Platform | Installs with | Notes |
|---|---|---|
| Windows | `winget` | Also installs Python 3.12 if no Python 3.10+ is found |
| macOS | Homebrew | Without Homebrew, install [VLC](https://www.videolan.org/vlc/) yourself |
| Linux | `apt`, `dnf`, `pacman` or `zypper` | Asks for your password through `sudo` |

Later launches skip all of this and start straight away. If a tool can't be installed automatically, nTwitch prints the command to install it yourself.

### With pip

If you prefer a normal Python install (Python 3.10 or newer):

```bash
pipx install git+https://github.com/nDustyWind/nTwitch.git     # or: pip install git+https://...
nTwitch
```

This adds an `nTwitch` command. VLC, Streamlink and ffmpeg are still installed on first launch if they are missing.

## Using nTwitch

On the first launch nTwitch asks one question: whether you want to log in to chat. You can skip it, since reading chat needs no account.

### Choosing channels

Type one or more channel names, separated by commas or spaces (`xqc, shroud`), or paste a `twitch.tv` link, and press `Enter`. nTwitch checks which channels are live, tells you about the ones that aren't, and opens the live ones. Next time, the channels you watched last are filled in for you.

**Favourites:** type a channel and press `F2` to star it (press `F2` again to remove it). Starred channels are listed below the box, live ones first with a green `● live`. Press `Tab` to move into the list, `Space` to tick channels, and `Enter` to watch.

### While watching

The active channel has a highlighted border. The keys act on it, and when you are logged in, messages you type go to its chat.

| Key | Action |
|---|---|
| `F1` or `Tab` | Make the next channel active |
| `F2` | Start or stop recording the active channel |
| `F3` | Save a clip of the active channel (the first press starts the clip buffer) |
| `F4` | Switch to different channels |
| `F5` | Settings: video quality, save folders, chat login |
| `Ctrl+L` | Clear the active channel's chat |
| `Ctrl+Q` or `Ctrl+C` | Quit and close every video window |

In chat, `★` marks the streamer, `◆` a moderator and `♦` a VIP. Messages that mention you are highlighted.

If a stream drops, nTwitch reconnects it (up to three times) and tells you when a channel goes offline. A VLC window you close yourself stays closed. To bring it back, press `F4` and then `Enter`, which reopens the video windows.

## Recordings and clips

**Recordings** (`F2`) are saved to `~/Videos/TwitchRecordings/<channel>/`. While recording, the stream is written as a `.ts` file, which stays playable even if nTwitch is killed. When you stop the recording, it is converted to `.mp4` in the background.

**Clips** (`F3`) are saved to `~/Videos/TwitchClips/<channel>/`. The first press starts a rolling buffer for the active channel. Each later press saves everything buffered, up to the last 10 minutes (at least 10 seconds are needed). The buffer is kept in short files on disk that are deleted as they age out, so it never grows past about 10 minutes of video. Only one channel is buffered at a time, and the status bar shows which one. Switching the active channel leaves the buffer alone; pressing `F3` on a different channel moves the buffer there and discards what was buffered before.

Saving as `.mp4` needs ffmpeg, which nTwitch installs for you. Without it, files stay `.ts`, which VLC plays fine. Recording and clip buffering each open their own connection to the stream, so they use extra bandwidth.

You can change both folders in `F5` settings or with `nTwitch --setup`.

## Chatting

Chat is read-only until you log in. To log in, press `F5` (or run `nTwitch --setup`) and:

1. Open [twitchtokengenerator.com](https://twitchtokengenerator.com/) and choose **Bot Chat Token**, then authorise with Twitch.
2. Copy the **Access Token** and paste it into nTwitch together with your Twitch username.

nTwitch checks the token with Twitch before saving it. The token is stored in your system's credential store (Windows Credential Manager, macOS Keychain or the Secret Service on Linux). If your system has none, it is saved in the config file instead, and nTwitch tells you so. You can revoke the token at any time under **Settings > Connections** on Twitch.

Twitch allows 20 chat messages per 30 seconds per account. More about how the token and your data are handled: [SECURITY.md](SECURITY.md).

## Command-line options

```text
nTwitch [CHANNEL ...] [options]
```

| Option | What it does |
|---|---|
| `CHANNEL ...` / `-c`, `--channels LIST` | Watch these channels and skip the picker (`--channels` takes a comma-separated list) |
| `-q`, `--quality QUALITY` | `best` (default), `1080p60`, `720p60`, `720p`, `480p` or `360p`. Overrides the saved setting for this session |
| `--no-chat` | Video only, no chat window |
| `--anon` | Read-only chat, even if you are logged in |
| `--simple-ui` | One plain scrolling list of chat instead of panes (read-only) |
| `--setup` | Rerun setup: chat login and save folders |
| `--debug` | Write a diagnostic log to `~/.twitch-terminal.log` |

```bash
nTwitch xqc shroud              # watch two channels straight away
nTwitch xqc -q 720p60           # lower quality, good for 3-4 streams at once
nTwitch xqc --no-chat           # just the video
```

`nTwitch` means whichever way you start it: `nTwitch.exe`, `nTwitch.bat`, `sh nTwitch.sh`, `python nTwitch.py` or the installed command.

At `best`, each stream uses up to about 8 Mbps. If streams stutter with several channels open, pick `720p60` or lower in `F5` settings. Saving settings restarts the video windows so the change takes effect.

## Configuration

Settings live in `~/.twitch-terminal-config.json`. You normally change them from `F5` settings or `nTwitch --setup`, but the file is plain JSON:

| Key | Meaning |
|---|---|
| `streamlink_quality` | Default video quality |
| `recording_path`, `clips_path` | Where recordings and clips are saved |
| `favorites`, `last_channels` | Starred channels and the channels you watched last |
| `twitch_username` | The account you chat as |
| `twitch_oauth` | Empty when the token is in the credential store (`token_in_credential_store` is then `true`) |
| `vlc_path` | The VLC executable nTwitch found |
| `skip_ffmpeg_install` | Set when installing ffmpeg failed, so it isn't retried on every launch (`--setup` retries it) |

To start over, log out in `F5` settings and delete the file. The next launch runs first-time setup again.

## Troubleshooting

| Problem | What to do |
|---|---|
| "Offline, or the channel doesn't exist" | Twitch answers both cases the same way. Check the spelling, or try again when the channel is live. |
| A tool couldn't be installed | Run the command nTwitch printed, then start nTwitch again. |
| Chat says the login failed | The token has expired or been revoked. Log in again with `F5` or `nTwitch --setup`. |
| Streams stutter or buffer | Lower the quality (`F5`), or watch fewer channels. |
| Streams stopped opening after working before | Twitch probably changed something on its side, so update Streamlink. With `nTwitch.exe`: `winget upgrade Streamlink.Streamlink`. With the launchers: `.venv/bin/python -m pip install -U streamlink` (`.venv\Scripts\python` on Windows). With pip: `pip install -U streamlink`. |
| The layout is cramped or symbols show as boxes | See [terminal setup](docs/terminal-setup.md). |
| Anything else | Run with `--debug`, then [open an issue](https://github.com/nDustyWind/nTwitch/issues/new/choose) with the relevant part of `~/.twitch-terminal.log`. |

## Known limitations

- Live streams only, no VODs. Chat is text only, without emote images.
- At most four channels at a time.
- A recording is converted to `.mp4` after you stop it. If you quit nTwitch during the conversion, the recording stays a `.ts` file, which still plays fine.
- Chat login uses a token from a third-party generator, because Twitch requires every app that logs in users to register its own client ID.

## Contributing

Bug reports and pull requests are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) explains how to set up a development environment, run the tests and find your way around the code.

## Credits and license

Built on [Streamlink](https://streamlink.github.io/), [VLC](https://www.videolan.org/), [Textual](https://textual.textualize.io/) and [Rich](https://github.com/Textualize/rich).

nTwitch is released under the [MIT License](LICENSE). It is not affiliated with or endorsed by Twitch Interactive, Inc. Please follow Twitch's Terms of Service.
