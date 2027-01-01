---
name: fric-retroprompt-fight
description: "Watch a fight scene from a video link or file and turn it into a pack of separate prompts: choreography and pace for Kling 4.5, Seedance or another video model, plus motivation, background music for Suno or ElevenLabs, sound effects, visual effects, acting per fighter and reactions of onlookers. Finds the moment that makes the fight memorable. Live action, anime, 3D or any style. Use for retroprompt de luta, prompt inverso, transformar luta em prompt, decupar coreografia, trilha de luta, música de fundo da luta, efeitos sonoros de luta, atuação dos lutadores, reverse-engineer a fight, fight video to prompt, fight music prompt."
---

# Fric Retroprompt Fight

Turn an existing fight into (1) a blow-by-blow breakdown and (2) a pack of paste-ready prompts. The fight is the centre. Around it, each in its own file: motivation, music, sound effects, visual effects, acting and the Chorus, the people who watch. The user takes only the parts they want. Reply in the user's language. Write the base prompt in English unless they ask otherwise. Never submit a generation or spend credits without approval.

Settle three choices early: the target model, the target style and which parts of the pack. If the user gave none, use Kling 4.5, the style of the source, and breakdown plus fight prompt, then list the other parts they can ask for. Say so in one line. File names, blocks and how they fit together are in [pack.md](references/pack.md).

## 1. Get the clip
Work with footage the user made or may use, including rehearsals filmed with actors. A local file is the simplest input and needs no download. Do not bypass logins, paywalls or copy protection.

Take a link or file and a start time. No end time means the end of the fight. For a link, run `scripts/baixar.py LINK`. It accepts public videos from the main video and social sites, including short vertical clips, saves to a temporary folder and prints duration, size and shape. If it fails, report the cause it prints: update yt-dlp and retry once for a reading error, and ask for the file when the site wants a login. Do not work around a login, and do not use browser cookies. Keep the source video and its frames out of any published repository.

## 2. Map before describing
Run `scripts/quadros.py VIDEO --start S --cuts` and an overview at 2 fps. Read every sheet. The cut list is a set of candidates: whip pans and passing bodies create false cuts, and cuts between similar framings get missed. Fast animation creates many more false cuts: raise `--threshold` to about 0.25 and compare both lists. Confirm each one by eye. In social clips, ignore interface, captions, stickers and watermarks, note reposted borders, and check whether the speed was changed. Separate fighting from held pauses, which carry the drama and need their own time.

## 3. Read the blows
- Fighting passages: 8 fps, 3 to 12 seconds at a time.
- Spins, grabs, disarms, hand changes and the finishing blow: native frame rate, larger tiles. These are where a first reading is usually wrong.
- For each exchange record: who starts, limb or weapon, path and height, distance, outcome (miss, parry, hit, grab), the receiver's reaction, and what changed (balance, side, level, weapon, initiative).
- Keep a weapon ledger: what each hand holds after every shot. If an object appears, vanishes or changes hand, go back and find the frame.
- Track screen side and axis at each cut.

Break down the whole scene, not only the blows, with the tables in [layers.md](references/layers.md), including pace. Give every shot a type: fight, close-up, pause or environment.

Open the breakdown with [memorable.md](references/memorable.md): the ten layers, and the **signature moment**, the second everybody will remember. Then read each layer the source has and the user wants:
1. **Motivation**, why they fight: [motivation.md](references/motivation.md).
2. **Choreography and pace**, this page.
3. **Soundtrack**, from the fight or from another reference: [music.md](references/music.md).
4. **Sound effects** and 5. **visual effects**, tied to each contact: [effects.md](references/effects.md).
6. **Acting** of each fighter: [acting.md](references/acting.md).
7. **The Chorus**, whoever watches: [chorus.md](references/chorus.md).
8. **Camera and cut**, 9. **space**, 10. **turns and cost**: [memorable.md](references/memorable.md).

For the full pack, or when the user asks for a team, put one agent on each layer over the same shared base, with a coordinator who checks conflicts in the frames and routes feedback: [team.md](references/team.md).

Mark every row **seen**, **deduced** (hidden by a cut, body or blur) or **uncertain**. Never present a deduction as seen. Say how each sound was obtained: heard, measured, read from subtitles or deduced from the picture.

## 4. Split for the model
Check the model's real limits in the available tool. Known in December 2026: Kling 4.5 Preview takes 3 to 45 seconds, Seedance 2.5 and 2.6 take 4 to 30. Use the ratio of the source, 9:16 for a vertical clip, unless the user wants another: a new ratio means reframing every shot. Break where both fighters are held still or locked, never mid-swing. Each block restates cast, place, rules and an opening state that matches the previous ending. Also write one 10 to 15 second test block from the densest passage, so accuracy is tested cheaply first.

## 5. Write the prompts
The fight prompt works alone. Order: format line, OPENING STATE, CHARACTERS, ACTING, CHORUS if there is one, LOOK, PLACE, FIGHT RULES, CAMERA AND CUT, VISUAL EFFECTS, SOUND EFFECTS, VOICES, MUSIC, SIGNATURE MOMENT, SHOTS. Keep each layer block to a few lines there; the full version goes in its own file. When the fight takes two or more clips, write `No music.` and make one separate track, so the music does not restart at every join.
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
- To adapt the fight, change CHARACTERS and PLACE, then recheck reach, weapon and surfaces in every shot. For any other layer, follow the table at the end of [layers.md](references/layers.md).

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
Run `scripts/conferir.py PROMPT.txt --max LIMIT --proibir NAMES` on every file of the pack. For the layer files it checks that cues are in order and inside the length. Add `--base ENGLISH.txt` for a mixed version to confirm that both have the same shots and times. Then reread each shot against the sheets, looking first at weapon hands, screen sides and who holds the advantage. Answer the six questions at the end of [memorable.md](references/memorable.md). Deliver the breakdown, the prompts, and a short list of deductions and risks. A checked prompt is not a tested one: say so until a video exists.

## 7. Compare a result
When the user brings a generated clip, sheet both at matching times. Name the first shot that diverges, the cause (not written, too dense, hidden by the camera, ignored by the model) and rewrite only that part. If the blows are right and one layer is weak, paste the full version of that layer and leave the shots alone.
