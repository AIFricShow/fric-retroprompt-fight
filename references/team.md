# Team reading

One reader looks at the blows and misses the rest. For a full pack, let several agents watch the same fight, one layer each, and let one coordinator put it together. Use it when the user asks for a team, for all layers, or for a careful reading, and the tool can run agents in parallel. It costs several times more usage than a single reading, so say that before starting unless the user already asked for the team. Without agents, do the same passes yourself, one layer at a time.

## Who does what
| Specialist | Layers | Writes |
|---|---|---|
| Fight | Choreography, pace, weapon ledger, space, turns and cost | Corrections and exact text swaps for the shots |
| Acting | Each fighter separately, motivation | `6-acting.txt` |
| Music | Background music, apart from the blows, and the user's reference tracks | `3-music.txt` |
| Sound effects | Contacts, misses, silences, breath and voices | `4-sfx.txt` |
| Camera and visual effects | Distance, movement, point of view, axis, cuts, effects | `5-vfx.txt` |
| Chorus | Everything behind and around the fighters | `7-chorus.txt`, if anyone watches or the user wants it |
| Coordinator | Shared base, conflicts, feedback, final pack | `0-breakdown.md`, `1-motivation.txt`, `2-fight.txt` |

Six specialists suit most fights. Split camera and visual effects when the source is full of effects, as in much anime. For a clip under 15 seconds, or a user who wants one or two layers, use only those specialists.

## 1. One base for everybody
The coordinator prepares it before anyone starts, in `analises/BASE.md`:
- path of the video, exact start and end, and one clock. Write both times when the file and the fight start at different points;
- the numbered shot list. Specialists report errors; they do not renumber;
- frame sheets already made, the audio cut to the fight and its measurements;
- role names, content limits, and what is out of bounds: no generation, no credits, no uploads;
- the coordinator's own guesses, labelled as guesses to confirm or knock down.

## 2. One layer, one file each
Give each specialist the base, its reference page, the exact files it may write and the marks **seen**, **deduced**, **uncertain**. Two specialists never write the same file. Ask for a short closing report: main findings, doubts, and what affects another layer. Ask for a version of its block in 60 words or fewer for the fight prompt. Keep heavy frame extraction to one process per agent.

## 3. Cross and send back
- When one specialist contradicts another or the base, open the frames yourself before choosing. Agreement between two agents is a good sign, not proof.
- Pass a finding to the layers it touches as a hypothesis, with the time to check.
- Correct the base, then ask only the affected specialist for only the affected part.
- Choose one signature moment and make every layer serve it.
- Check that timings match across layers: the stop in the music, the last hit in the sound, the held frame in the picture.

## 4. Assemble and take feedback
Apply the swaps to the shots, insert the short blocks, reread the whole prompt for contradictions between hands, sides, damage and sound, then run `conferir.py` on every file. Route the user's feedback to the layer it belongs to: a remark about the music reopens the music, not the fight. Record in the breakdown what the team corrected.
