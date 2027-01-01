# Fric Retroprompt Fight

**Watch a fight. Get the prompt that restages it.**

[Português](README.pt-BR.md)

An agent skill for AI filmmakers. Give it a fight, as a file or a link, and a start time. It reads the choreography blow by blow and writes timed prompts for Kling 4.5, Seedance or another video model, plus separate prompts for the acting, the sound, the effects, the music and the story around it.

A regular prompt goes from idea to video. A retroprompt goes the other way, from finished scene to prompt.

## What you get

- **A prompt pack in ten layers.** The fight is the centre and works alone. Take only what you want:
  1. **Motivation.** Revenge, escape, protection: why they fight, and how it shows in the way they move.
  2. **Choreography and pace.** Every blow, every pause.
  3. **Soundtrack.** It studies the music behind the fight, or another reference you choose, and writes a prompt for a new piece in Suno, ElevenLabs Music or another tool.
  4. **Sound effects.** Blades, cloth, steps, impact and silence, with room left for the music.
  5. **Visual effects.** Sparks, trails, dust, flashes and transitions, each tied to its cause.
  6. **Acting.** One score per fighter, such as a young man fighting in fear against an older one who is sure he will win.
  7. **The Chorus.** Whoever watches, and how their reaction tells us what to feel.
  8. **Camera and cut.** What we see, and when it is taken away.
  9. **Space.** The place as weapon, obstacle and danger.
  10. **Turns and cost.** Who is winning, why it changes and what is lost.
- **The signature moment.** The one second everybody will remember, and what the rest of the scene does to protect it.
- **A blow-by-blow breakdown.** Who attacks, the path of the weapon, miss, parry or grab, how the other fighter reacts and who gains the advantage.
- **Honest labels.** Every row is marked as seen, deduced or uncertain, because cuts and motion blur hide things.
- **A weapon ledger.** What each hand holds after every shot.
- **Prompts in English.** With a reading copy of the shots in your language if you need one. On request, it also writes an experimental version with Chinese actions, to compare on models that read Chinese.
- **A content review.** Flags what may be blocked by the video service and lightens the scene without disguising it. It does not guarantee approval.
- **Paste-ready prompts.** Split to fit the model's maximum length, plus a short test block to try first.

**Team reading.** For the full pack, the skill can put one agent on each layer of the same fight. A coordinator checks the frames when two of them disagree. It uses several times more of your plan than a single reading.

## Film your own fight

You do not need a finished scene. Rehearse the fight with actors or friends, film it on a phone, and let the skill turn it into a prompt. Then change the characters, the place and the style.

For a clean reading, keep both bodies in frame from head to feet, dress the fighters in different colours, and use good light. Use safe props and rehearse slowly.

## Links and vertical clips

A link works when the video is public and opens without a login, including short vertical clips. The skill never uses your password or browser cookies. If a site refuses, save the video yourself, when you are allowed to, and give the file to the skill.

Vertical clips keep their 9:16 shape in the breakdown and in the prompt, unless you ask for another ratio.

## Why a prompt instead of uploading the video

Some models accept a reference video, and that can be the better choice when you want to copy a movement closely. A prompt helps when you want to:

- change fighters, weapons, place, camera or style without carrying over the look of the original
- edit a single blow and leave the rest alone
- take the same fight to different models, including ones that only accept text
- generate without uploading the source clip to the video model

## Styles

You choose the look. The choreography stays and the prompt adapts: live action, 2D anime, 3D animation, stop motion or another style you describe. If you do not choose, it keeps the style of the source.

## Models

| Model | Length per generation | Status |
|---|---|---|
| Kling 4.5 Preview | 3 to 45 s | Main target, prompts written, no video generated yet |
| Seedance 2.5 and 2.6 | 4 to 30 s | Supported by the format, not tried yet |
| Others | Checked before writing | Not tried yet |

Limits checked in December 2026. They can change and can vary by app. In a studio tool that plans the film for you, such as Higgsfield Anime Studio, use the breakdown and prompt as the fight brief.

## Install

```bash
npx skills add AIFricShow/fric-retroprompt-fight
```

You also need a current [yt-dlp](https://github.com/yt-dlp/yt-dlp), ffmpeg with ffprobe, Python 3.9 or newer, and Pillow. Install yt-dlp with Homebrew or its official download: with an old Python, pip installs an outdated version that some sites refuse. numpy is optional and makes the music measurements better.

```bash
python3 -m pip install Pillow
```

## Use

Ask your agent:

> Use fric-retroprompt-fight on this link, starting at 0:14: [video link]

The bundled scripts also work on their own:

```bash
python3 scripts/baixar.py LINK --out clip
python3 scripts/quadros.py fight.mp4 --start 0:14 --cuts
python3 scripts/quadros.py fight.mp4 --start 0:18 --end 0:29 --fps 8 --out sheets
python3 scripts/musica.py fight.mp4 --start 0:14 --end 1:02
python3 scripts/conferir.py prompt.txt --max 45
python3 scripts/conferir.py mixed.txt --base english.txt
```

`baixar.py` saves a public video and reports its duration and shape. `quadros.py` finds cuts and builds contact sheets with timestamps. `musica.py` measures volume, sections and tempo. `conferir.py` checks the times in the prompts.

## Status

Early prototype, tried on six fights so far: one live action and five animated, from anime to stick figures. The prompts have not yet been compared with a generated video. The layers around the fight are newer. Every fight has some of them, but not always all, and one pack covers only a 12-second test. The skill measures the music but cannot name instruments by ear, so listen once and correct it. Fast exchanges can still be misread, so check the breakdown before you spend credits.

The scripts run on your computer. Your AI agent reads the contact sheets they produce, so those frames go to the AI service you use.

This skill does not depend on any other skill. yt-dlp, ffmpeg and Pillow are separate projects with their own licenses. They are not included here, and you install them yourself. For a local file, yt-dlp is not needed.

## Use it well

Use videos you made or have permission to use. You are responsible for respecting copyright and the terms of the source platform.

Study and adapt choreography. Bring your own characters, setting, dialogue and music. The music prompt asks for a new piece, never a copy of the original track.

## Credits

The idea of a separate content review came from [seedance-2.0](https://github.com/Emily2040/seedance-2.0) by Iamemily2050 (MIT). The text here is original.

## License

[MIT](LICENSE)

Created by Ricardo Barbosa, Fric.
