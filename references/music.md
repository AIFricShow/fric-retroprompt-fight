# Fight music

A new piece that does the same job under the fight. Function carries over; melody, lyrics and recording do not. The music may come from the fight itself or from another video the user points to.

## Measure
Run `scripts/musica.py FILE --start S --end E --json ref.json`. It gives volume over time, attacks, silences, sections and tempo candidates. It does not give genre, instruments, key, melody or lyrics.

In a finished scene, blows and voices are measured together with the music:
- **Tempo:** use it only with medium or high confidence, and always report half and double. With `low`, or `window_bpm` jumping about, write "tempo uncertain" and ask the user to tap along.
- **Sections:** heavy effects hide musical changes. Compare the volume every 2 s with the picture.
- A track without effects, when the user has one, is a better reference than the scene.

Unless you processed the audio by ear, say that you did not hear it. Ask for one listen: which instruments, where do you tap your foot, is there a voice, what must stay? Their answer outranks your deductions. Never present instruments you chose as instruments you heard.

## What music does in a fight
Record these before any instrument:
- **Side:** whose fight is it scoring? The hero's effort, the enemy's threat, or the clash?
- **Entry:** with the first blow, before it, or late?
- **Pulse against blows:** on the hits, or a steady drive under them?
- **Turns:** what changes when the advantage changes: density, register, a new player, a stop.
- **Pauses:** does it drop under close-ups, or hold the tension?
- **Room for effects:** where the music thins out so that blades and blows are heard.
- **Finish:** before, with or after the last blow. Silence before it is often the strongest choice.

A fight cue has to develop. A loop with one beat goes flat, so give each section one new thing.

## Fit it to the prompt's clock
- Beats between two moments = seconds × BPM ÷ 60.
- BPM that lands both on a beat = 60 × beats ÷ seconds.

Choose two or three moments that must land and let the rest breathe. Music models rarely hit exact times, so plan to slide or cut the track in the edit.

## Write `3-music.txt`
1. **Style prompt:** function and mood, broad genre, tempo and metre, lead instruments with roles, rhythm, harmony, voices, space, path of energy, ending.
2. **Structure:** `[Intro] 0:00-0:12, quiet. Who plays, what changes.` One line per section, tied to the fight.
3. **Short version:** two sentences, for small fields and a cheap first test.
4. **Hits:** two or three times to line up in the edit.

Separate the four with titles. For Suno, the style goes in the style field and the bracketed tags in the lyrics field, with the instrumental switch on. ElevenLabs Music accepts sections in a plan and can redo one of them. Tags are guidance, not commands. Check length, field sizes and terms on the official pages before writing a limit; checked in December 2026: ElevenLabs Music v2.5 takes 3 s to 10 min. No official maximum was found for Suno.

Say `Instrumental only, no vocals` unless the user wants voices. A wordless choir counts as vocals.

## Limits
- No artist, composer, song, film or label as the style, and no nickname that points to one. If the user names one, turn it into audible traits.
- No notes, riffs, lyrics or samples from the reference.
- Do not upload the reference to a music service unless the user holds the rights and approves that upload.
- Make a new choice in at least two of tempo, key, instruments and form.
- This lowers the risk of copying. It does not guarantee the result is free to use.

## Compare
`scripts/musica.py NEW --against ref.json` when the brief kept the reference's shape. If tempo or length changed on purpose, compare with the brief, then watch it against the picture.
