---
name: fric-retroprompt-fight
description: "Watch a fight scene from a video link or file and turn its choreography into a timed prompt for Kling 4.5, Seedance or another video model. Use for retroprompt de luta, prompt inverso, transformar luta em prompt, decupar coreografia, reverse-engineer a fight, fight video to prompt."
---

# Fric Retroprompt Fight

Turn an existing fight into (1) a blow-by-blow breakdown and (2) paste-ready prompts that restage its choreography. Reply in the user's language. Write prompts in English unless they ask otherwise. Never submit a generation or spend credits without approval.

## 1. Get the clip
Take a link or file and a start time. No end time means the end of the fight. Download with a current `yt-dlp` into a temporary folder; if the site refuses, update yt-dlp before anything else. Do not use browser cookies unless the user offers them. Keep the source video and its frames out of any published repository.

## 2. Map before describing
Run `scripts/quadros.py VIDEO --start S --cuts` and an overview at 2 fps. Read every sheet. The cut list is a set of candidates: whip pans and passing bodies create false cuts, and cuts between similar framings get missed. Confirm each one by eye. Separate fighting from held pauses, which carry the drama and need their own time.

## 3. Read the blows
- Fighting passages: 8 fps, 3 to 12 seconds at a time.
- Spins, grabs, disarms, hand changes and the finishing blow: native frame rate, larger tiles. These are where a first reading is usually wrong.
- For each exchange record: who starts, limb or weapon, path and height, distance, outcome (miss, parry, hit, grab), the receiver's reaction, and what changed (balance, side, level, weapon, initiative).
- Keep a weapon ledger: what each hand holds after every shot. If an object appears, vanishes or changes hand, go back and find the frame.
- Track screen side and axis at each cut.

Mark every row **seen**, **deduced** (hidden by a cut, body or blur) or **uncertain**. Never present a deduction as seen. Say when audio was not analysed.

## 4. Split for the model
Check the model's real limits in the available tool. Break where both fighters are held still or locked, never mid-swing. Each block restates cast, place, rules and an opening state that matches the previous ending. Also write one 10 to 15 second test block from the densest passage, so accuracy is tested cheaply first.

## 5. Write the prompt
Order: format line, OPENING STATE, CHARACTERS, LOOK, PLACE, FIGHT RULES, SOUND, SHOTS.
- Header: `..., N seconds, RATIO, K shots joined by hard cuts at the times given.`
- Shots: `Shot 1 (0.0-1.6s). Framing and camera. Action.` Times are continuous and start at zero.
- Describe action as cause and result: attack, path, contact or miss, reaction, new position. One main exchange per second is a sensible ceiling. In a long take list the beats in order.
- Name fighters by role and separate them by height, build, colour and weapon. Do not use names of actors, characters or productions, or transcribe their dialogue; describe the intent of a line or use the user's own.
- Keep wounds restrained and off camera unless the user directs otherwise.
- To adapt the fight, change CHARACTERS and PLACE, then recheck reach, weapon and surfaces in every shot.

## 6. Check
Run `scripts/conferir.py PROMPT.txt --max LIMIT --proibir NAMES`. Then reread each shot against the sheets, looking first at weapon hands, screen sides and who holds the advantage. Deliver the breakdown, the prompts, and a short list of deductions and risks. A checked prompt is not a tested one: say so until a video exists.

## 7. Compare a result
When the user brings a generated clip, sheet both at matching times. Name the first shot that diverges, the cause (not written, too dense, hidden by the camera, ignored by the model) and rewrite only that part.
