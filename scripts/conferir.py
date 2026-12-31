#!/usr/bin/env python3
"""Confere os tempos e os nomes proibidos de um prompt de luta.

  python3 conferir.py PROMPT.txt --max 45 --proibir "Nome do ator" "Nome do personagem"
"""
import argparse, re, sys
from pathlib import Path

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("prompt", type=Path, nargs="+")
p.add_argument("--max", type=float, default=45, help="duracao maxima do modelo em segundos")
p.add_argument("--proibir", nargs="*", default=[])
a = p.parse_args()
failed = False
for path in a.prompt:
    text = path.read_text(encoding="utf-8")
    errors, notes = [], []
    head = re.search(r"(\d+) seconds, .*?(\d+) shots", text)
    shots = [(int(n), float(x), float(y)) for n, x, y in
             re.findall(r"^Shot (\d+) \((\d+\.\d)-(\d+\.\d)s\)", text, re.M)]
    if not head or not shots:
        errors.append("cabecalho ou planos ausentes")
    else:
        secs, count = int(head[1]), int(head[2])
        if [s[0] for s in shots] != list(range(1, count + 1)):
            errors.append("numeracao ou total de planos nao bate")
        if shots[0][1] != 0 or shots[-1][2] != secs:
            errors.append(f"planos cobrem {shots[0][1]}-{shots[-1][2]} s, pedido {secs} s")
        if secs > a.max:
            errors.append(f"{secs} s passa do limite de {a.max:g} s")
        for one, two in zip(shots, shots[1:]):
            if one[2] != two[1]:
                errors.append(f"buraco ou sobreposicao entre os planos {one[0]} e {two[0]}")
        for n, x, y in shots:
            if y <= x:
                errors.append(f"plano {n} sem duracao")
            elif y - x < 0.5:
                notes.append(f"plano {n} tem {y - x:.1f} s, risco de o modelo pular")
    errors += [f"nome proibido: {w}" for w in a.proibir if w.lower() in text.lower()]
    failed |= bool(errors)
    print(f"{'ERRO' if errors else 'OK'}  {path.name}  {len(shots)} planos  {len(text.split())} palavras")
    for line in errors + notes:
        print("   -", line)
sys.exit(failed)
