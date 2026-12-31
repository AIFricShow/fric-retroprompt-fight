# Mixed prompt: English rules, Chinese actions

A directing choice for models that read both languages well, such as Kling and Seedance. It has not been proven better than plain English, so deliver both versions and compare them on the same short block.

## Three texts, one fight
1. **English base.** Written first. It is the reference for every later change.
2. **Mixed prompt.** Everything stays in English except the text of each shot, which is written in Chinese.
3. **Reading copy.** The shots in the user's language, for review. Never ask someone to approve Chinese they cannot read without it.

When a blow changes, change the base, then the mixed version, then the reading copy.

## Writing the shots
- Keep the label in English: `Shot 3 (2.2-2.9s).` The checker and the header depend on it.
- Keep fighter names exactly as in CHARACTERS, in Latin capitals. `HUNTER` in the rules and a translated name in the shots may be read as two people.
- Open with framing and camera, then the side of the screen each fighter holds, then the action.
- Repeat the fighter's name at each change of subject. Avoid 他 and 她 when both fighters could fit.
- One verb of movement per clause. Order beats with 先, 随即, 接着, 最后.
- Finish each blow: path, height, result, reaction. A blow with no written result tends to become a hit.
- Tell the two kinds of left apart: 画面左侧 is the left of the screen, 左手 is the fighter's left hand.
- Translate the movement, not the English sentence. Leave out idioms, poetry and martial arts move names, because they describe a style and not a path.
- Translate back into the user's language without looking at the base. Any difference is an error to fix.

## Working vocabulary

| Movement | Chinese |
|---|---|
| horizontal cut at face height | 横扫面部高度 |
| downward cut from overhead | 从头顶向下劈 |
| thrust | 直刺 |
| lean back from the waist | 从腰部向后仰 |
| slip sideways | 侧身让过 |
| duck under the blade | 俯身从剑下穿过 |
| parry, blades touch | 用剑格挡，两剑相碰 |
| blades locked | 两剑相抵，僵持不动 |
| miss, no contact | 落空，没有碰到 |
| clamp the forearm | 扣住前臂 |
| take the weapon away | 夺下武器 |
| step back, lose ground | 后退，让出距离 |
| full turn | 转身一圈 |
| hold still | 静止不动 |

## Technique note
Open every delivered file with a short note, above a line reading `=== PROMPT ===`. Only the text below that line goes to the model.

```
TECHNIQUE
Breakdown: fric-retroprompt-fight, from [source or "own footage"]
Format: English base / mixed, English rules and Chinese actions
Content review: done, [what changed]
Tested: no / yes, [model, date]
```

If other skills took part, name what each one did.
