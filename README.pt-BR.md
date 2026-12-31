# Fric Retroprompt Fight

**Assista a uma luta. Receba o prompt para refazê-la.**

[English](README.md)

Uma skill para AI filmmakers. Você manda o link de um vídeo e o tempo inicial. Ela lê a luta golpe a golpe e escreve prompts cronometrados para o Kling 4.5, o Seedance ou outro modelo de vídeo.

Um prompt comum vai da ideia ao vídeo. O retroprompt faz o caminho contrário, da cena pronta ao prompt.

## O que você recebe

- **Decupagem golpe a golpe.** Quem ataca, o caminho da arma, se errou, foi aparado ou agarrado, como o outro reage e quem ganha vantagem.
- **Clareza sobre a certeza.** Cada linha indica se a ação foi vista, deduzida ou é incerta, porque cortes e borrões escondem coisas.
- **Controle das armas.** O que cada mão segura depois de cada plano.
- **Prompts prontos para colar.** Divididos conforme a duração máxima do modelo, com um bloco curto para testar primeiro.

## Instalar

```bash
npx skills add AIFricShow/fric-retroprompt-fight
```

Também é preciso ter o [yt-dlp](https://github.com/yt-dlp/yt-dlp) atualizado, o ffmpeg com ffprobe, o Python 3.9 ou mais novo e o Pillow:

```bash
python3 -m pip install Pillow
```

## Usar

Peça ao seu agente:

> Use a fric-retroprompt-fight neste link, a partir de 0:14: [link do vídeo]

Os scripts também funcionam sozinhos:

```bash
python3 scripts/quadros.py luta.mp4 --start 0:14 --cuts
python3 scripts/quadros.py luta.mp4 --start 0:18 --end 0:29 --fps 8 --out folhas
python3 scripts/conferir.py prompt.txt --max 45
```

O `quadros.py` acha os cortes e monta folhas de quadros com o tempo marcado. O `conferir.py` verifica se os planos do prompt cobrem toda a duração, sem buracos.

## Estado

Protótipo inicial, usado em uma luta até agora. Os prompts ainda não foram comparados com um vídeo gerado. Trocas rápidas podem ser lidas errado, então confira a decupagem antes de gastar créditos.

Os scripts rodam no seu computador. O seu agente de IA lê as folhas de quadros que eles produzem.

## Use bem

Use vídeos seus ou que você tenha autorização para usar. Você é responsável por respeitar os direitos autorais e os termos da plataforma de origem.

Estude e adapte coreografias. Traga seus próprios personagens, cenário e falas.

## Licença

[MIT](LICENSE)

Criado por Ricardo Barbosa, Fric.
