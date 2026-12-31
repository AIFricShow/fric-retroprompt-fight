---
name: fric-retroprompt-fight
description: "Watch a fight scene from a video link or file and turn its choreography into a timed prompt for Kling 4.5, Seedance or another video model, in live action, anime, 3D or any other style. Use for retroprompt de luta, prompt inverso, transformar luta em prompt, decupar coreografia, reverse-engineer a fight, fight video to prompt."
---

# Fric Retroprompt Fight

Turn an existing fight into (1) a blow-by-blow breakdown and (2) paste-ready prompts that restage its choreography. Reply in the user's language. Write the base prompt in English unless they ask otherwise. Never submit a generation or spend credits without approval.

Settle two choices early: the target model and the target style. If the user gave neither, use Kling 4.5 and the style of the source, and say so in one line.

## 1. Get the clip
Work with footage the user made or may use, including rehearsals filmed with actors. A local file is the simplest input and needs no download. Do not bypass logins, paywalls or copy protection.

Take a link or file and a start time. No end time means the end of the fight. Download with a current `yt-dlp` into a temporary folder; if the site refuses, update yt-dlp before anything else. Do not use browser cookies unless the user offers them. Keep the source video and its frames out of any published repository.

## 2. Map before describing
Run `scripts/quadros.py VIDEO --start S --cuts` and an overview at 2 fps. Read every sheet. The cut list is a set of candidates: whip pans and passing bodies create false cuts, and cuts between similar framings get missed. Fast animation creates many more false cuts: raise `--threshold` to about 0.25 and compare both lists. Confirm each one by eye. Separate fighting from held pauses, which carry the drama and need their own time.

## 3. Read the blows
- Fighting passages: 8 fps, 3 to 12 seconds at a time.
- Spins, grabs, disarms, hand changes and the finishing blow: native frame rate, larger tiles. These are where a first reading is usually wrong.
- For each exchange record: who starts, limb or weapon, path and height, distance, outcome (miss, parry, hit, grab), the receiver's reaction, and what changed (balance, side, level, weapon, initiative).
- Keep a weapon ledger: what each hand holds after every shot. If an object appears, vanishes or changes hand, go back and find the frame.
- Track screen side and axis at each cut.

Break down the whole scene, not only the blows. Give every shot a type: fight, close-up, pause or environment. Then record its layers separately, following [layers.md](references/layers.md): camera, action, dialogue intent, music, voices and sound effects.

Mark every row **seen**, **deduced** (hidden by a cut, body or blur) or **uncertain**. Never present a deduction as seen. Say how each sound was obtained: heard, measured, read from subtitles or deduced from the picture.

## 4. Split for the model
Check the model's real limits in the available tool. Known in December 2026: Kling 4.5 Preview takes 3 to 45 seconds, Seedance 2.5 and 2.6 take 4 to 30. Break where both fighters are held still or locked, never mid-swing. Each block restates cast, place, rules and an opening state that matches the previous ending. Also write one 10 to 15 second test block from the densest passage, so accuracy is tested cheaply first.

## 5. Write the prompt
Order: format line, OPENING STATE, CHARACTERS, LOOK, PLACE, FIGHT RULES, SOUND, SHOTS.
- Header: `..., N seconds, RATIO, K shots joined by hard cuts at the times given.`
- Shots: `Shot 1 (0.0-1.6s). Framing and camera. Action.` Times are continuous and start at zero.
- Describe action as cause and result: attack, path, contact or miss, reaction, new position. One main exchange per second is a sensible ceiling. In a long take list the beats in order.
- Name fighters by role and separate them by height, build, colour and weapon. Do not use names of actors, characters or productions, or transcribe their dialogue; describe the intent of a line or use the user's own.
- Keep wounds restrained and off camera unless the user directs otherwise.
- Set the style in the format line and LOOK, and keep the choreography the same. Then adjust how motion is drawn:
  - Live action: real weight, natural motion blur, no exaggerated impacts.
  - 2D anime: name the drawing technique, line, shading and frame rhythm. Hold key poses briefly before contact and allow impact frames or speed lines only if the user wants them.
  - 3D animation: describe materials, shape language and how far bodies stretch.
  - Stop motion or other styles: describe the materials and the frame stepping.
- Do not name a living artist, studio or existing title as the style. Describe what is visible.
- To adapt the fight, change CHARACTERS and PLACE, then recheck reach, weapon and surfaces in every shot.

Deliver the prompt in English. If the user does not read English well, add a reading copy of the shots in their language.

Open every delivered file with a short note, above a line reading `=== PROMPT ===`. Only the text below that line goes to the model. If other skills took part, name what each one did.

```
TECHNIQUE
Breakdown: fric-retroprompt-fight, from [source or "own footage"]
Format: English / mixed, English rules and Chinese actions
Content review: done, [what changed]
Tested: no / yes, [model, date]
```

Optional, only when the user asks: a mixed version with English rules and Chinese actions, for models that read Chinese well. It is an untested alternative. Follow [mixed-prompt.md](references/mixed-prompt.md).

Before delivery run [content-review.md](references/content-review.md) on every version.

## 6. Check
Run `scripts/conferir.py PROMPT.txt --max LIMIT --proibir NAMES`, and add `--base ENGLISH.txt` for a mixed version to confirm that both have the same shots and times. Then reread each shot against the sheets, looking first at weapon hands, screen sides and who holds the advantage. Deliver the breakdown, the prompts, and a short list of deductions and risks. A checked prompt is not a tested one: say so until a video exists.

## 7. Compare a result
When the user brings a generated clip, sheet both at matching times. Name the first shot that diverges, the cause (not written, too dense, hidden by the camera, ignored by the model) and rewrite only that part.
