# Contributing to nTwitch

Bug reports, ideas and pull requests are welcome. For anything bigger than a small fix, please open an issue first so we can agree on the approach before you spend time on it.

## Reporting a bug

Use the [bug report form](https://github.com/nDustyWind/nTwitch/issues/new?template=bug_report.yml). The most useful thing you can attach is a debug log:

```bash
nTwitch --debug        # reproduce the problem, quit, then open ~/.twitch-terminal.log
```

The log never contains your chat token, but it can contain your Twitch username and chat messages, so skim it before posting.

Security problems should not go in a public issue; see [SECURITY.md](SECURITY.md).

## Development setup

You need Python 3.10 or newer, plus VLC and Streamlink if you want to watch streams while developing. nTwitch installs VLC and Streamlink itself on first run.

```bash
git clone https://github.com/nDustyWind/nTwitch.git
cd nTwitch
python -m venv .venv
# Windows: .venv\Scripts\activate     macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"

nTwitch                # or: python -m ntwitch
```

The launchers (`nTwitch.bat`, `nTwitch.sh`) use the same `.venv` folder, so they keep working alongside an editable install.

## Tests

```bash
python -m pytest
```

The suite needs no network, VLC or Twitch account: Streamlink, the credential store and chat connections are replaced with fakes. CI runs it on Windows, macOS and Linux with the oldest and newest supported Python. Please add a test with every bug fix and feature.

| File | Covers |
|---|---|
| `tests/test_core.py` | channel parsing, chat formatting and notices, TLS chat connection, config file and credential store, tool discovery |
| `tests/test_clips.py` | the rolling clip buffer and saving clips |
| `tests/test_recordings.py` | converting stopped recordings to mp4, and finishing or skipping that on quit |
| `tests/test_ui.py` | the Textual screens, driven headlessly with Textual's pilot |

## How the code is organised

| Module | Responsibility |
|---|---|
| `cli.py` | Entry point: argument parsing, the main loop, `TwitchViewer` (one viewing session) |
| `bootstrap.py` | Installs missing Python packages before anything imports them |
| `tools.py` | Finds or installs VLC, Streamlink and ffmpeg; process helpers |
| `setup.py` | First-run and `--setup` wizard |
| `config_manager.py` | Reads and writes `~/.twitch-terminal-config.json` (atomic writes) |
| `credentials.py` | Chat token in the OS credential store, via `keyring` |
| `stream_manager.py` | Live checks and one Streamlink + VLC process per channel |
| `chat_client.py` | Twitch IRC over TLS: reading, sending, reconnecting, notices |
| `recording_manager.py` | `F2` recordings |
| `clip_manager.py` | `F3` rolling clip buffer |
| `terminal_ui.py` | Textual UI: channel picker, chat panes, settings screen |
| `theme.py` | Colours shared by the UI and the plain console output |

A few rules keep the app working:

- **`bootstrap.py` and `tools.py` must only import the standard library.** They run before the third-party packages are installed.
- **Chat text is untrusted.** Build it with `rich.text.Text` and pass it through `clean_text()`. Never put it into a markup string, or a chat message could restyle the UI or send terminal escape sequences.
- **Never print while the Textual UI is running.** Use `logger` for diagnostics (only written with `--debug`) and `notify()`/`set_status()` for messages meant for the user.
- **Blocking work runs off the event loop.** Calls into Streamlink, ffmpeg or the file system go through `asyncio.to_thread`.

There is no formatter or linter configured. Follow the style around your change: PEP 8, type hints on public functions, lines up to about 110 characters.

## Pull requests

1. Branch from `main` and keep each pull request to one topic.
2. Run `python -m pytest` before pushing; CI must be green before merging.
3. Update `README.md` when you change behaviour, keys or options.

Write commit messages in the imperative ("Fix clip buffer on channel switch", not "fixed stuff"), with a subject of 72 characters or less. Use the body to explain *why* the change is needed when it isn't obvious.

## Building the Windows executable

```bash
python build_scripts/build.py      # writes dist/nTwitch.exe
```

The exe bundles Python and every package. VLC, Streamlink and ffmpeg are still installed on first launch, just like the script version.

## Releasing

Maintainers only:

1. Bump `version` in `pyproject.toml` in a pull request and merge it.
2. Tag the merge commit and push the tag:

   ```bash
   git tag -a v1.2.0 -m "nTwitch 1.2.0"
   git push origin v1.2.0
   ```

The [release workflow](.github/workflows/release.yml) runs the tests, builds `nTwitch.exe` and publishes a GitHub release with the exe, a SHA-256 checksum and generated notes. It stops if the tag doesn't match the version in `pyproject.toml`. Edit the notes on GitHub afterwards if they need more context.
