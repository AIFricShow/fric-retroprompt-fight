#!/usr/bin/env python3
"""Baixa um video de um link publico para uma pasta temporaria e resume o arquivo.

  python3 baixar.py LINK
  python3 baixar.py LINK --out PASTA --max-height 1080
  python3 baixar.py ARQUIVO.mp4            (so le os dados)
Precisa de yt-dlp e ffmpeg. Nao usa login nem cookies. Baixe so o que voce pode usar.
"""
import argparse, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
from urllib.parse import urlparse

# trecho da mensagem do yt-dlp -> o que dizer ao usuario
CAUSES = [
    (("no video found",), "nenhum video aberto ao publico nesse link. Pode ser privado, apagado ou exigir login."),
    (("ip address is blocked",), "o site bloqueia essa publicacao para esta conexao."),
    (("login required", "log in", "logged-in", "sign in", "cookies", "registered users", "empty media response"),
     "o site pediu login. Peca o arquivo do video ao usuario; nao contorne o login."),
    (("private", "not available", "unavailable", "removed", "no longer", "does not exist", "404"),
     "o video e privado, foi apagado ou nao abre nesta regiao."),
    (("no video",), "a publicacao nao tem video."),
    (("429", "403", "rate-limit", "rate limit", "blocked"), "o site recusou o acesso agora. Espere alguns minutos e tente uma vez mais."),
    (("timed out", "timeout", "unable to connect", "resolve"), "a conexao falhou."),
    (("needs to be reloaded", "cannot parse", "unable to extract", "unsupported url", "unexpected response"),
     "o yt-dlp nao conseguiu ler a pagina. Atualize o yt-dlp e tente uma vez mais."),
]


def explain(text):
    low = text.lower()
    for keys, message in CAUSES:
        if any(k in low for k in keys):
            return message
    return "causa desconhecida."


def summary(path):
    raw = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)])
    data = json.loads(raw)
    video = next((s for s in data["streams"] if s["codec_type"] == "video"), None)
    if not video:
        sys.exit("O arquivo nao tem imagem, so som.")
    w, h = video["width"], video["height"]
    turn = next((abs(int(d["rotation"])) for d in video.get("side_data_list", []) if "rotation" in d), 0)
    if turn in (90, 270):
        w, h = h, w
    a, b = video["r_frame_rate"].split("/")
    shape = "vertical" if h > w * 1.05 else "horizontal" if w > h * 1.05 else "quadrado"
    return {"file": str(path), "seconds": round(float(data["format"]["duration"]), 2), "width": w, "height": h,
            "fps": round(int(a) / int(b), 3), "shape": shape,
            "audio": any(s["codec_type"] == "audio" for s in data["streams"])}


def download(link, out, limit, tool):
    # --ignore-config: impede que cookies da configuracao pessoal entrem sem o usuario saber
    run = subprocess.run(
        [tool, "--ignore-config", "--no-playlist", "--playlist-items", "1", "--no-progress",
         "--socket-timeout", "20", "--retries", "2",
         "-f", "bv*+ba/b", "-S", f"res:{limit},vcodec:h264,ext:mp4:m4a", "--merge-output-format", "mp4",
         "--print", "after_move:filepath", "-o", str(out / "clipe.%(ext)s"), "--", link],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    files = [x for x in run.stdout.splitlines() if x and Path(x).is_file()]
    if files:
        return Path(files[-1])
    errors = [x for x in run.stderr.splitlines() if x.startswith("ERROR")]
    detail = (errors or ["sem detalhe"])[-1][:300]
    sys.exit(f"Nao baixou: {explain(detail)}\nDetalhe: {detail}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("source", help="link publico ou arquivo local")
    p.add_argument("--out", type=Path, help="pasta de destino (padrao: temporaria)")
    p.add_argument("--max-height", type=int, default=1080, help="limite do menor lado, em pixels")
    a = p.parse_args()
    if Path(a.source).is_file():
        print(json.dumps(summary(Path(a.source)), ensure_ascii=False))
        return
    if urlparse(a.source).scheme not in ("http", "https"):
        p.error("passe um link http(s) ou um arquivo que exista")
    tool = os.environ.get("YTDLP") or shutil.which("yt-dlp")
    if not tool:
        sys.exit("Falta o yt-dlp. No Mac: brew install yt-dlp. Outros: https://github.com/yt-dlp/yt-dlp/wiki/Installation")
    out = a.out or Path(tempfile.mkdtemp(prefix="retroprompt-"))
    out.mkdir(parents=True, exist_ok=True)
    print(json.dumps(summary(download(a.source, out, a.max_height, tool)), ensure_ascii=False))


if __name__ == "__main__":
    main()
