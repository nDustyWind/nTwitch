# Terminal setup

nTwitch draws its interface inside your terminal window and adapts to whatever size that window is. It can't resize the window itself, so this page covers how to get a comfortable layout.

## Which terminal

Any modern terminal works: **Windows Terminal**, **iTerm2** or the macOS Terminal, and GNOME Terminal, Konsole, kitty, Alacritty or WezTerm on Linux.

The old Windows console (the one `cmd.exe` opened before Windows Terminal) works too, but its colours and symbols look rougher. On Windows 11 you can make Windows Terminal the default, so double-clicking `nTwitch.bat` or `nTwitch.exe` opens there: in Windows Terminal open **Settings > Startup > Default terminal application** and pick **Windows Terminal**.

## Window size

| What you're doing | Comfortable size |
|---|---|
| Channel picker | 80 columns × 25 rows (the box is 76 columns wide) |
| 1-2 channels | 100 columns or more |
| 3-4 channels | 120-160 columns |
| Any number of channels | 30+ rows, so each pane shows plenty of chat |

The chat panes share the width equally. Resize the window while nTwitch is running and the layout follows straight away.

To make every new Windows Terminal window bigger, set **Settings > Startup > Launch size** (columns and rows). Making the font smaller (`Ctrl` + mouse wheel in most terminals) or going full screen (`F11` in Windows Terminal) also gives you more room.

## Symbols and colours

The UI uses a few symbols: `★ ◆ ♦` for chat badges, `●` for live favourites and a braille spinner while channels are checked. The default fonts of the terminals above have all of them. If you see empty boxes instead, switch the terminal font to one with wider coverage, such as Cascadia Mono, JetBrains Mono or any Nerd Font.

Set the environment variable `NO_COLOR=1` for a monochrome UI.

## No room for panes?

Run `nTwitch --simple-ui` to get one plain scrolling list of chat messages, each tagged with its channel. This mode has no panes and no input box, so it is read-only.
