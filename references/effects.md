# Sound effects and visual effects

Two layers that sell the same contact. Work from the list of blows: each one gets a sound, a picture effect, both or neither.

# Sound effects

## Map
Columns: shot, time, source on screen, sound, weight (light, medium, heavy), certainty.

| Family | Examples | Note |
|---|---|---|
| Approach | whoosh of blade or limb, cloth snap, footwork | comes before contact; a miss has only this |
| Contact | blade on blade, blade on wood or shield, fist, shin, palm | name both materials |
| Tail | ring, scrape of locked blades, body falling, debris | tells how hard it was |
| Body | landing, slide, grip, armour, breath | keeps fighters heavy |
| Place | wind, crowd, water, room echo | runs under everything |
| Power | charge, hum, release | give each fighter a distinct one |
| Silence | effects drop out before or after the main blow | write it as a cue |

Swords: separate the quick **tick** of a parry, the **ring** of a clean clash, the **scrape** of a slide and the **grind** of a lock. Using the same clang for all flattens the fight.

If you cannot listen, say so. `musica.py VIDEO --marks TIMES` shows whether there is an attack near a blow, which is a clue, not proof of which sound it is.

## Write
- In the fight prompt, `SOUND EFFECTS`: the palette in two or three lines, plus the two or three moments that matter, by shot number.
- In `4-sfx.txt`: one short prompt per sound, because effect models make one sound at a time. Each has a cue number, time on the prompt's clock, length, materials, weight, distance and tail. End each with `no music, no voice`.
- Leave room for the music. Not every movement needs a sound: choose the contacts that count, and let the others be cloth and air. Music and effects take turns at being in front. If a drum already marks the blow, the effect gets shorter, not louder.
- Repeated blows: make three variations of one sound, not twelve different ones.

Format: `Cue 4 (5.4-6.0s). Shin blocks a low kick. Dull, dry, bone and cloth, close, no tail.`

# Visual effects

## Map
Columns: shot, effect, trigger, start and end, what it hides, certainty.

| Family | Examples |
|---|---|
| On contact | flash, sparks, impact frame, dust ring, camera shake, freeze |
| On motion | trail, smear, speed lines, blur, afterimage |
| Power | aura, lightning, fire, light on faces and ground |
| Place | cracks, debris, dust, rain, broken objects |
| Time | slow motion, ramp, held frame, skipped frames |
| Transitions | hard cut, match cut, whip pan, body or cloth wiping the lens, flash to white, split screen, inverted colour |
| Grade | colour change at a turn, darkening, monochrome frames |

A transition is an effect with a job. Note what it hides, such as a change of position, and keep that job when changing its look.

## Write
Block `VISUAL EFFECTS`: rules first (which fighter owns which colour, how large, how long), then the moments by shot number. In `5-vfx.txt` give the full list, and for an editor the time and length of each.
- Tie every effect to a cause. Free-floating effects hide the choreography.
- Keep effects behind or around the contact point, not over the hands or blades.
- One large effect per phrase of blows. If all are large, none is.
- State what never happens: `no glow on WARDEN's skin`, `no slow motion`.
- Effects belong to a style. Live action takes sparks, dust and shake. Impact frames and speed lines belong to anime, unless the user mixes them on purpose.
- Give powers an original design. Do not copy a recognisable symbol, technique or its name.
