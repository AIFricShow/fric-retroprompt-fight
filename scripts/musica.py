#!/usr/bin/env python3
"""Mede a musica de fundo de uma luta: volume, ataques, silencios, secoes e andamento.

  python3 musica.py TRILHA --json ref.json
  python3 musica.py VIDEO --start 0:14 --end 1:02 --marks 0:18,0:31.5
  python3 musica.py GERADA --against ref.json

Precisa de ffmpeg e ffprobe. Com numpy mede tambem o espectro e acha melhor os ataques.
Nao reconhece genero, instrumento, tom nem letra. Roda tudo no computador.
Os tempos contam a partir do inicio do trecho medido.
"""
import argparse, json, math, re, subprocess, sys
from array import array
from operator import mul

try:
    import numpy as np
except ImportError:
    np = None

FLOOR = -90.0
MAX_SECONDS = 900 if np is not None else 240


def seconds(value):
    total = 0.0
    for part in str(value).split(":"):
        total = total * 60 + float(part)
    return total


def db(power):
    return max(FLOOR, 10 * math.log10(power)) if power > 0 else FLOOR


def probe(path):
    run = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
         "stream=codec_type:format=duration", "-of", "json", "-i", path],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if run.returncode:
        sys.exit(run.stderr.strip()[-400:] or "arquivo ilegivel")
    data = json.loads(run.stdout)
    if not data.get("streams"):
        sys.exit("o arquivo nao tem audio")
    return float(data["format"]["duration"])


def decode(path, start, length, rate):
    """Audio em mono, e o volume integrado (LUFS) na mesma passada."""
    run = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-nostdin", "-ss", str(start), "-t", str(length),
         "-i", path, "-map", "0:a:0", "-af", "ebur128=framelog=quiet", "-ac", "1", "-ar", str(rate),
         "-f", "f32le", "-"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if run.returncode:
        sys.exit(run.stderr.decode(errors="replace")[-600:])
    found = re.findall(r"I:\s+(-?[0-9.]+) LUFS", run.stderr.decode(errors="replace"))
    return run.stdout, float(found[-1]) if found else None


def analyse_numpy(raw, rate, hop):
    x = np.frombuffer(raw, dtype="<f4")
    n = len(x) // hop
    power = (x[:n * hop].reshape(n, hop).astype("f8") ** 2).mean(axis=1)
    size = 1024
    win = np.hanning(size).astype("f4")
    freqs = np.fft.rfftfreq(size, 1 / rate)
    edges = [(freqs < 250), (freqs >= 250) & (freqs < 2000), (freqs >= 2000)]
    padded = np.concatenate([np.zeros(size // 2, "f4"), x, np.zeros(size, "f4")])
    flux, bands, last = [], [], np.zeros(len(freqs))
    for first in range(0, n, 2000):
        idx = np.arange(first, min(first + 2000, n))[:, None] * hop + np.arange(size)
        mag = np.abs(np.fft.rfft(padded[idx] * win, axis=1)) / win.sum()
        logm = np.log1p(1000 * mag)
        flux.append(np.maximum(np.diff(np.vstack([last, logm]), axis=0), 0).mean(axis=1))
        bands.append(np.stack([(mag ** 2)[:, e].sum(axis=1) for e in edges], axis=1))
        last = logm[-1]
    return power.tolist(), np.concatenate(flux).tolist(), np.vstack(bands)


def analyse_plain(raw, hop):
    x = array("f")
    x.frombytes(raw)
    if sys.byteorder == "big":
        x.byteswap()
    power, edge = [], []
    for i in range(0, len(x) - hop + 1, hop):
        part = x[i:i + hop]
        power.append(sum(map(mul, part, part)) / hop)
        edge.append(sum((b - a) ** 2 for a, b in zip(part, part[1:])) / hop)
    flux = [0.0] * len(power)
    for v in (power, edge):
        last = 0.0
        for i, p in enumerate(moving_mean(v, 2)):  # 50 ms, para nao contar a propria onda grave
            now = math.log1p(1e4 * p)
            flux[i] += max(0.0, now - last)
            last = now
    return power, flux


def moving_mean(v, half):
    acc = [0.0]
    for a in v:
        acc.append(acc[-1] + a)
    n = len(v)
    return [(acc[min(n, i + half + 1)] - acc[max(0, i - half)]) /
            (min(n, i + half + 1) - max(0, i - half)) for i in range(n)]


def find_onsets(flux, fps, least):
    if not flux or max(flux) <= 0:
        return []
    top = sorted(flux)[int(len(flux) * 0.99)] or max(flux)
    base = moving_mean(flux, int(fps * 0.4))
    reach = max(1, int(fps * 0.03))
    out = []
    for i, v in enumerate(flux):
        if v < base[i] + max(least, 0.15 * top) or v < max(flux[max(0, i - reach):i + reach + 1]):
            continue
        t = i / fps
        if out and t - out[-1][0] < 0.07:
            continue
        out.append((round(t, 3), round(min(1.0, v / top), 2)))
    return out


def find_silences(power, fps, limit, shortest):
    out, first = [], None
    for i, p in enumerate(power + [1.0]):
        if db(p) < limit:
            first = i if first is None else first
        elif first is not None:
            if (i - first) / fps >= shortest:
                out.append([round(first / fps, 2), round(i / fps, 2)])
            first = None
    return out


def level_curve(power, fps, step):
    out, i = [], 0
    while int(i * step * fps) < len(power):
        part = power[int(i * step * fps):max(int((i + 1) * step * fps), int(i * step * fps) + 1)]
        out.append(round(db(sum(part) / len(part)), 1))
        i += 1
    return out


def find_sections(curve, step, silences, shortest=4.0, jump=3.0):
    """Divide a curva onde o volume medio muda. Um crescendo longo vira degraus."""
    v = [max(-60.0, a) for a in curve]
    # mediana de 2,5 s, para um golpe ou pausa curta nao virar secao
    v = [sorted(v[max(0, i - 2):i + 3])[len(v[max(0, i - 2):i + 3]) // 2] for i in range(len(v))]
    acc = [0.0]
    for a in v:
        acc.append(acc[-1] + a)
    least = max(1, int(shortest / step))

    def split(a, b):
        best = None
        for k in range(a + least, b - least + 1):
            left, right = (acc[k] - acc[a]) / (k - a), (acc[b] - acc[k]) / (b - k)
            gain = (k - a) * (b - k) / (b - a) * (left - right) ** 2
            if best is None or gain > best[0]:
                best = (gain, k, abs(left - right))
        if best is None or best[2] < jump:
            return []
        return split(a, best[1]) + [best[1]] + split(best[1], b)

    # silencio de 1 s ou mais e sempre uma fronteira
    fixed = {0, len(v)} | {min(len(v), round(t / step)) for s in silences if s[1] - s[0] >= 1 for t in s}
    fixed = sorted(fixed)
    marks = sorted(set(fixed + [k for a, b in zip(fixed, fixed[1:]) for k in split(a, b)]))
    return [(a, b, sum(curve[a:b]) / (b - a)) for a, b in zip(marks, marks[1:]) if b > a]


def correlation(env, longest):
    n = len(env)
    longest = min(longest, n // 2)
    if np is not None:
        e = np.array(env)
        size = 2 ** math.ceil(math.log2(2 * n))
        full = np.fft.irfft(np.abs(np.fft.rfft(e, size)) ** 2)[:longest + 1].tolist()
    else:
        full = [sum(map(mul, env, env[k:])) for k in range(longest + 1)]
    zero = full[0] / n
    return [full[k] / (n - k) / zero for k in range(longest + 1)] if zero > 0 else []


def tempo_scores(env, fps, beats):
    """Forca da repeticao em cada BPM: media da autocorrelacao nos multiplos do pulso."""
    ac = correlation(env, int(fps * 60 / 40 * beats) + 2)
    out = {}
    for half in range(80, 481):
        bpm, got = half / 2, []
        for k in range(1, beats + 1):
            lag = k * 60 * fps / bpm
            i = int(lag)
            if i + 1 < len(ac):
                got.append(ac[i] + (ac[i + 1] - ac[i]) * (lag - i))
        if len(got) >= 2:
            out[bpm] = sum(got) / len(got)
    return out


def weighted(bpm, score):
    # preferencia leve pela faixa perto de 110 BPM, so para ordenar oitavas empatadas
    return score * math.exp(-0.5 * (math.log2(bpm / 110) / 1.0) ** 2)


def find_tempo(flux, fps, onsets):
    base = moving_mean(flux, int(fps * 0.5))
    env = moving_mean([max(0.0, a - b) for a, b in zip(flux, base)], 1)
    mean = sum(env) / len(env) if env else 0
    env = [a - mean for a in env]
    none = {"confidence": "none", "candidates": [], "note": "no steady pulse measured"}
    if len(env) < fps * 6 or len(onsets) < 8:
        return dict(none, note="too short or too few attacks to estimate a tempo")
    scores = tempo_scores(env, fps, 8)
    if not scores:
        return none
    peaks = [b for b in scores if scores[b] >= scores.get(b - .5, -9) and scores[b] >= scores.get(b + .5, -9)]
    peaks.sort(key=lambda b: -weighted(b, max(0, scores[b])))
    chosen = []
    for b in peaks:
        if scores[b] > 0.05 and all(abs(b / c - 1) > 0.04 for c in chosen):
            chosen.append(b)
    if not chosen:
        return none
    best = chosen[0]
    # o mesmo pulso aparece em janelas de 20 s? metade e dobro contam como o mesmo
    size, local = int(fps * 20), []
    if len(env) >= size * 1.5:
        for a in range(0, len(env) - size + 1, size // 2):
            s = tempo_scores(env[a:a + size], fps, 4)
            if s:
                b = max(s, key=lambda q: weighted(q, max(0, s[q])))
                local.append(b if s[b] > 0.1 else None)
    same = [b for b in local if b and any(abs(b / (best * m) - 1) < 0.04 for m in (0.5, 1, 2))]
    steady = len(same) / len(local) if local else None
    strength = scores[best]
    if strength >= 0.4 and (steady is None or steady >= 0.7):
        level = "high" if steady is not None else "medium"
    elif strength >= 0.2 and (steady is None or steady >= 0.5):
        level = "medium"
    else:
        level = "low"
    return {"best_bpm": best, "confidence": level, "strength": round(strength, 2),
            "steady_windows": None if steady is None else round(steady, 2), "window_bpm": local,
            "candidates": [{"bpm": b, "strength": round(scores[b], 2)} for b in chosen[:5]],
            "half_time": best / 2, "double_time": best * 2,
            "note": "confidence is about the pulse, not about half or double time: tap along to decide"}


def measure(path, a):
    total = probe(path)
    start = seconds(a.start)
    end = min(seconds(a.end) if a.end else total, total)
    if not 0 <= start < end:
        sys.exit("trecho invalido")
    cut = end - start > MAX_SECONDS
    length = min(end - start, MAX_SECONDS)
    rate, hop = (22050, 256) if np is not None else (8000, 80)
    raw, lufs = decode(path, start, length, rate)
    raw = raw[:len(raw) // 4 * 4]
    fps, bands = rate / hop, None
    if np is not None:
        power, flux, bands = analyse_numpy(raw, rate, hop)
    else:
        power, flux = analyse_plain(raw, hop)
    if not power:
        sys.exit("nenhum audio lido no trecho")
    onsets = find_onsets(flux, fps, 0.03 if np is not None else 0.4)
    step = 0.5
    curve = level_curve(power, fps, step)
    length = len(raw) / 4 / rate
    silences = find_silences(power, fps, a.silence_db, a.silence_min)
    sections = []
    for i, j, level in find_sections(curve, step, silences):
        t0, t1 = i * step, min(j * step, length)
        third = max(1, (j - i) // 3)
        drift = sum(curve[j - third:j]) / third - sum(curve[i:i + third]) / third
        row = {"start": round(t0, 2), "end": round(t1, 2), "level_db": round(level, 1),
               "trend": "rising" if drift > 3 else "falling" if drift < -3 else "steady",
               "onsets_per_s": round(sum(t0 <= t < t1 for t, _ in onsets) / max(t1 - t0, .01), 2)}
        if bands is not None:
            part = bands[int(t0 * fps):max(int(t1 * fps), int(t0 * fps) + 1)].sum(axis=0)
            if part.sum() > 0:
                low, mid, high = (part / part.sum() * 100).round().astype(int).tolist()
                row["energy_pct"] = {"below_250hz": low, "250_2000hz": mid, "above_2000hz": high}
        sections.append(row)
    out = {"start_in_file": start, "duration": round(length, 2), "truncated": cut,
           "method": "numpy spectral flux" if np is not None else "plain energy (less precise)",
           "integrated_lufs": lufs, "tempo": find_tempo(flux, fps, onsets), "sections": sections,
           "silence_count": len(silences), "silences": silences,
           "onset_count": len(onsets),
           "strongest_hits": sorted(sorted(onsets, key=lambda o: -o[1])[:12]),
           "level_step_s": step, "level_db": curve, "onsets": [t for t, _ in onsets]}
    if a.marks:
        out["marks"] = []
        for m in map(seconds, a.marks.split(",")):
            near = min(out["onsets"], key=lambda t: abs(t - m), default=None)
            out["marks"].append({"mark": m, "nearest_onset": near,
                                 "offset_s": None if near is None else round(near - m, 3)})
    return out


def longest(silences, n=8):
    return sorted(sorted(silences, key=lambda s: s[0] - s[1])[:n])


def compare(ref, new):
    def resample(v, n=40):
        return [v[min(len(v) - 1, int(i * len(v) / n))] for i in range(n)]
    a, b = (resample([max(-60, q) for q in d["level_db"]]) for d in (ref, new))
    ma, mb = sum(a) / 40, sum(b) / 40
    va, vb = sum((q - ma) ** 2 for q in a), sum((q - mb) ** 2 for q in b)
    shape = None
    if min(va, vb) / 40 > 1:  # curva quase plana nao tem forma para comparar
        shape = round(sum((p - ma) * (q - mb) for p, q in zip(a, b)) / math.sqrt(va * vb), 2)
    ta, tb = ref["tempo"].get("best_bpm"), new["tempo"].get("best_bpm")
    relation = "not comparable"
    if ta and tb:
        names = {1: "same", 0.5: "half time of the reference", 2: "double time of the reference"}
        relation = next((n for m, n in names.items() if abs(tb / (ta * m) - 1) < 0.04), "different")
    return {"duration": [ref["duration"], new["duration"]],
            "tempo": {"bpm": [ta, tb], "relation": relation,
                      "confidence": [ref["tempo"]["confidence"], new["tempo"]["confidence"]]},
            "energy_curve_match": shape,
            "section_starts": [[s["start"] for s in d["sections"]] for d in (ref, new)],
            "silence_count": [ref["silence_count"], new["silence_count"]],
            "longest_silences": [longest(ref["silences"]), longest(new["silences"])],
            "onsets_per_s": [round(d["onset_count"] / d["duration"], 2) for d in (ref, new)]}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("media")
    p.add_argument("--start", default="0")
    p.add_argument("--end")
    p.add_argument("--marks", help="tempos da imagem, separados por virgula, contados do inicio do trecho")
    p.add_argument("--silence-db", type=float, default=-50, help="abaixo disto e silencio (dBFS)")
    p.add_argument("--silence-min", type=float, default=0.3, help="silencio mais curto, em segundos")
    p.add_argument("--json", help="salva a medicao completa")
    p.add_argument("--against", help="medicao anterior, para comparar")
    a = p.parse_args()
    out = measure(a.media, a)
    if a.json:
        with open(a.json, "w") as f:
            json.dump(out, f)
    if a.against:
        with open(a.against) as f:
            shown = compare(json.load(f), out)
    else:
        shown = {k: v for k, v in out.items() if k not in ("onsets", "level_db", "level_step_s", "silences")}
        shown["longest_silences"] = longest(out["silences"])
        shown["level_db_every_2s"] = out["level_db"][::4]
    print(json.dumps(shown, indent=1))


if __name__ == "__main__":
    main()
