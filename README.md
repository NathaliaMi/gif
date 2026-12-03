# 🏋️ Hyrox Cheer

A tiny animated cheer-on card for a friend racing Hyrox. A cartoon cheerleader
with pom-poms jumps and waves while a runner in a yellow HYROX tee pumps along
the track, with hearts flying his way and a big **GO GO GO!** banner.

Built with pure Python and `tkinter` - **no installs, no dependencies.**

## Run it

```bash
python hyrox_cheer.py              # shows "YOU'VE GOT THIS, CHAMP!"
python hyrox_cheer.py "Arjun"      # shows "YOU'VE GOT THIS, ARJUN!"
```

Press `Esc` or close the window to quit.

## Requirements

- Python 3.7+
- `tkinter` (included with Python on Windows and macOS).
  On Debian/Ubuntu: `sudo apt install python3-tk`

## Customize

Everything is drawn in code in `hyrox_cheer.py`:

- `girl(t)` and `boy(t)` draw the two characters (colors are plain hex strings).
- `draw(t)` draws the sky, track, hearts and text.
- Change the default name on the `NAME = ...` line.

## License

MIT - see [LICENSE](LICENSE).
