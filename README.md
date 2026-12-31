# Fric Retroprompt Fight

**Watch a fight. Get the prompt that restages it.**

[Português](README.pt-BR.md)

An agent skill for AI filmmakers. Give it a video link and a start time. It reads the fight blow by blow and writes timed prompts for Kling 4.5, Seedance or another video model.

A regular prompt goes from idea to video. A retroprompt goes the other way, from finished scene to prompt.

## What you get

- **A blow-by-blow breakdown.** Who attacks, the path of the weapon, miss, parry or grab, how the other fighter reacts and who gains the advantage.
- **Honest labels.** Every row is marked as seen, deduced or uncertain, because cuts and motion blur hide things.
- **A weapon ledger.** What each hand holds after every shot.
- **Paste-ready prompts.** Split to fit the model's maximum length, plus a short test block to try first.

## Install

```bash
npx skills add AIFricShow/fric-retroprompt-fight
```

You also need a current [yt-dlp](https://github.com/yt-dlp/yt-dlp), ffmpeg with ffprobe, Python 3.9 or newer, and Pillow:

```bash
python3 -m pip install Pillow
```

## Use

Ask your agent:

> Use fric-retroprompt-fight on this link, starting at 0:14: [video link]

The bundled scripts also work on their own:

```bash
python3 scripts/quadros.py fight.mp4 --start 0:14 --cuts
python3 scripts/quadros.py fight.mp4 --start 0:18 --end 0:29 --fps 8 --out sheets
python3 scripts/conferir.py prompt.txt --max 45
```

`quadros.py` finds cuts and builds contact sheets with timestamps. `conferir.py` checks that the shots in a prompt cover the full duration without gaps.

## Status

Early prototype, tried on one fight so far. The prompts have not yet been compared with a generated video. Fast exchanges can still be misread, so check the breakdown before you spend credits.

The scripts run on your computer. Your AI agent reads the contact sheets they produce.

## Use it well

Use videos you made or have permission to use. You are responsible for respecting copyright and the terms of the source platform.

Study and adapt choreography. Bring your own characters, setting and dialogue.

## License

[MIT](LICENSE)

Created by Ricardo Barbosa, Fric.
