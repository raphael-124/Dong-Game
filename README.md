# Dong Game (Pong)

Classic Pong rebuilt in Python with Turtle graphics: visible arena walls, keyboard / mouse / AI controls, and timed matches that end in WIN, LOSE or DRAW.

## Running

Requires Python 3 with Tk (on Arch: `sudo pacman -S tk`).

```bash
python main.py
```

Setup dialogs let you pick the ball speed, controls, paddle movement and match length.

## Controls

- **keys**: left paddle `W`/`S`, right paddle `Up`/`Down` (hold or press mode)
- **mouse**: right paddle follows the mouse, left paddle `W`/`S`
- **ai**: you play the left paddle with `W`/`S`, the computer plays the right one

## Features

- Visible barricades drawn exactly where the ball bounces
- Goal lines and a dashed center line
- Countdown timer, and every match ends with WIN, LOSE or DRAW
- Ball speeds up after each paddle hit (capped)
- Smooth paddle movement, clamped exactly at the walls

## Demo

![Dong-Game AI vs AI gameplay](demo/demo.gif)

`demo/demo.mp4` is a 22 second AI vs AI match recorded at the game's
phone-style portrait resolution (450x800). `demo.py` plays the same match
live, so it can be recorded again any time.

## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to get started. Feel free to open an issue for bugs, ideas, or questions.

## Support

If you find this project useful, consider giving it a ⭐ on GitHub — it helps others discover it.
