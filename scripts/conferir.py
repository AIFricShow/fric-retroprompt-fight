#!/usr/bin/env python3
"""Confere os tempos e os nomes proibidos de um prompt de luta.

  python3 conferir.py PROMPT.txt --max 45 --proibir "Nome do ator" "Nome do personagem"
  python3 conferir.py MISTO.txt --base INGLES.txt
  python3 conferir.py 4-sfx.txt        (camadas: confere pistas "Cue 1 (0.0-0.8s)" e secoes "[Intro] 0:00-0:12")
"""
import argparse, re, sys
from pathlib import Path

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("prompt", type=Path, nargs="+")
p.add_argument("--max", type=float, default=45, help="duracao maxima do modelo em segundos")
p.add_argument("--proibir", nargs="*", default=[])
p.add_argument("--base", type=Path, help="versao em ingles, para comparar planos, tempos e regras")
a = p.parse_args()


def split(path):
    """Separa a nota de tecnica, as regras e os planos."""
    text = path.read_text(encoding="utf-8").split("=== PROMPT ===")[-1].strip()
    rules, *rest = re.split(r"^SHOTS:?[ \t]*$", text, maxsplit=1, flags=re.M)
    shots = rest[0] if rest else ""
    return text, rules.strip(), re.findall(r"^Shot \d+ \([^)]*\)", shots, re.M)


failed = False
for path in a.prompt:
    text, rules, labels = split(path)
    errors, notes = [], []
    head = re.search(r"(\d+) seconds, .*?(\d+) shots", text)
    shots = [(int(n), float(x), float(y)) for n, x, y in
             re.findall(r"^Shot (\d+) \((\d+\.\d)-(\d+\.\d)s\)", text, re.M)]
    cues = [(float(x), float(y)) for x, y in re.findall(r"^Cue \d+ \((\d+\.\d)-(\d+\.\d)s\)", text, re.M)]
    parts = [(int(a) * 60 + int(b), int(c) * 60 + int(d)) for a, b, c, d in
             re.findall(r"^\[[^\]]+\] (\d+):(\d\d)-(\d+):(\d\d)", text, re.M)]
    if not head and (layer := re.search(r"(\d+) seconds", text)):
        # arquivo de camada: sem planos, com pistas, secoes ou so texto
        secs = int(layer[1])
        for kind, items in (("pista", cues), ("secao", parts)):
            for x, y in items:
                if y <= x or y > secs:
                    errors.append(f"{kind} {x:g}-{y:g} s sem duracao ou fora dos {secs} s")
            if items != sorted(items):
                errors.append(f"{kind}s fora de ordem")
        if parts and (parts[0][0] != 0 or parts[-1][1] != secs or
                      any(one[1] != two[0] for one, two in zip(parts, parts[1:]))):
            errors.append(f"secoes nao cobrem 0 a {secs} s sem buracos")
        if not cues and not parts:
            notes.append("sem tempos para conferir, so nomes")
    elif not head and not re.search(r"^SHOTS|^Shot \d", text, re.M):
        notes.append("so texto: conferi apenas os nomes")
    elif not head or not shots:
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
    if a.base:
        _, base_rules, base_labels = split(a.base)
        if not labels or not base_labels:
            errors.append("nao achei a linha SHOTS para comparar com a base")
        if labels != base_labels:
            errors.append("planos ou tempos diferentes da base")
        if rules != base_rules:
            errors.append("regras diferentes da base")
    errors += [f"nome proibido: {w}" for w in a.proibir if w.lower() in text.lower()]
    failed |= bool(errors)
    print(f"{'ERRO' if errors else 'OK'}  {path.name}  {len(shots) or len(cues) or len(parts)} itens  {len(text.split())} palavras")
    for line in errors + notes:
        print("   -", line)
sys.exit(failed)
