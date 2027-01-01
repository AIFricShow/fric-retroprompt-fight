# The prompt pack

The fight is the centre. Everything around it comes in its own file, so the user can take one part and leave the rest.

| File | For | Works alone? |
|---|---|---|
| `0-breakdown.md` | the user, to read and correct. Opens with [memorable.md](memorable.md) | yes |
| `1-motivation.txt` | a chat assistant, to write the scene around the fight | yes |
| `2-fight.txt` | the video model | yes, it carries a short version of every layer |
| `3-music.txt` | a music model or a composer | yes |
| `4-sfx.txt` | a sound effects model or a sound editor | yes |
| `5-vfx.txt` | replaces VISUAL EFFECTS, or briefs an editor | no for video, yes for an edit |
| `6-acting.txt` | replaces ACTING, or directs actors | no for video, yes for a rehearsal |
| `7-chorus.txt` | adds CHORUS after ACTING | no |

Camera, space, turns and the signature moment have no file of their own: they only make sense inside the fight, so they live in the breakdown and in `2-fight.txt`.

Deliver the breakdown and the fight prompt always. Write the other files when asked for the full pack or for that layer. If the user names only one layer, deliver only that one. A layer with nothing in the source gets one line in the breakdown, not an invented file.

## Blocks
In `2-fight.txt` each layer sits under its own title. In files 5, 6 and 7 the text below `=== PROMPT ===` is the fuller version of that block, with the same title. To use it, paste it over the short one. All files share shot numbers, fighter names and times, so a pasted block still fits.

Do not paste every full block at once. A long prompt competes with itself, and the blows are the first thing to suffer. Start with the short version and expand the layer that came out weak.

## Where the sound comes from
Choose once, and write it in the note of the fight prompt.

| Choice | In the fight prompt | Use when |
|---|---|---|
| All from the video model | effects, voices and one music line | a quick test, or one clip |
| **Music separate** (default for two or more clips) | effects and voices, then `No music.` | the music would restart at every cut between clips |
| All separate | `No music, no speech`, or mute the clip | the sound will be edited by hand |

## Time
Prompts often run slower than the source. Music, effects and picture must all follow the **prompt's** clock, not the source's. In the breakdown keep both columns. For several clips, add a table with the start of each clip in the whole fight, and give the music one continuous timeline.

## Mixing references
The user may bring the fight from one video, the music from another and the acting from a third. Make one breakdown for each, choose the fight as the frame, and take whole layers from the others. Name the source of each layer in the breakdown. Then fit the borrowed layer to the fight's times.
