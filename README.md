# playlist-duration-calculator

Total runtime of a playlist of video durations, at different playback speeds.

## Features
- Sums MM:SS / H:MM:SS durations
- Average item length
- Runtime at 1.25x / 1.5x / 2x speed
- No external dependencies

## Usage

```bash
python3 playlist_duration_calculator.py 12:30 8:45 1:02:10
python3 playlist_duration_calculator.py --help
```

## Tests

```bash
python3 -m unittest test_playlist_duration_calculator -v
```

## License

MIT
