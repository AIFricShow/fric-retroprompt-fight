# Fric Retroprompt Fight

**Assista a uma luta. Receba o prompt para refazê-la.**

[English](README.md)

Uma skill para AI filmmakers. Você manda uma luta, em arquivo ou link, e o tempo inicial. Ela lê a coreografia golpe a golpe e escreve prompts cronometrados para o Kling 4.5, o Seedance ou outro modelo de vídeo.

Um prompt comum vai da ideia ao vídeo. O retroprompt faz o caminho contrário, da cena pronta ao prompt.

## O que você recebe

- **A cena inteira em camadas.** Luta, closes, pausas, câmera, sentido das falas, trilha, vozes e efeitos, para mudar uma delas ou combinar camadas de duas decupagens.
- **Decupagem golpe a golpe.** Quem ataca, o caminho da arma, se errou, foi aparado ou agarrado, como o outro reage e quem ganha vantagem.
- **Clareza sobre a certeza.** Cada linha indica se a ação foi vista, deduzida ou é incerta, porque cortes e borrões escondem coisas.
- **Controle das armas.** O que cada mão segura depois de cada plano.
- **Prompts em inglês.** Com uma leitura dos planos no seu idioma, se precisar. A pedido, escreve também uma versão experimental com ações em chinês, para comparar em modelos que leem chinês.
- **Revisão de conteúdo.** Aponta o que o serviço de vídeo pode bloquear e deixa a cena mais leve, sem disfarçar nada. Não garante aprovação.
- **Prompts prontos para colar.** Divididos conforme a duração máxima do modelo, com um bloco curto para testar primeiro.

## Grave a sua própria luta

Você não precisa de uma cena pronta. Ensaie a luta com atores ou amigos, grave no celular e deixe a skill transformar em prompt. Depois troque os personagens, o lugar e o estilo.

Para uma boa leitura, mantenha os dois corpos inteiros no quadro, vista os lutadores com cores diferentes e use boa luz. Use objetos seguros e ensaie devagar.

## Por que um prompt em vez de subir o vídeo

Alguns modelos aceitam vídeo de referência, e essa pode ser a melhor escolha para copiar um movimento de perto. O prompt ajuda quando você quer:

- trocar lutadores, armas, lugar, câmera ou estilo sem carregar o visual do original
- mudar um golpe só e deixar o resto como está
- levar a mesma luta para modelos diferentes, inclusive os que só aceitam texto
- gerar sem subir o vídeo de origem no modelo de vídeo

## Estilos

Você escolhe o visual. A coreografia fica e o prompt se adapta: filme realista, anime 2D, animação 3D, stop motion ou outro estilo que você descrever. Se você não escolher, ela mantém o estilo do vídeo de origem.

## Modelos

| Modelo | Duração por geração | Situação |
|---|---|---|
| Kling 4.5 Preview | 3 a 45 s | Alvo principal, prompts escritos, nenhum vídeo gerado ainda |
| Seedance 2.5 e 2.6 | 4 a 30 s | O formato atende, ainda não testado |
| Outros | Conferida antes de escrever | Ainda não testados |

Limites conferidos em dezembro de 2026. Eles podem mudar e variar conforme o aplicativo. Em um estúdio que planeja o filme por você, como o Higgsfield Anime Studio, use a decupagem e o prompt como briefing da luta.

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
python3 scripts/conferir.py misto.txt --base ingles.txt
```

O `quadros.py` acha os cortes e monta folhas de quadros com o tempo marcado. O `conferir.py` verifica se os planos do prompt cobrem toda a duração, sem buracos.

## Estado

Protótipo inicial, usado em duas lutas até agora, uma em live action e uma em anime. Os prompts ainda não foram comparados com um vídeo gerado. Trocas rápidas podem ser lidas errado, então confira a decupagem antes de gastar créditos.

Os scripts rodam no seu computador. O seu agente de IA lê as folhas de quadros que eles produzem, então esses quadros vão para o serviço de IA que você usa.

Esta skill não depende de nenhuma outra skill. O yt-dlp, o ffmpeg e o Pillow são projetos separados, com licenças próprias. Eles não vêm incluídos aqui, e você mesmo instala. Para um arquivo do seu computador, o yt-dlp não é necessário.

## Use bem

Use vídeos seus ou que você tenha autorização para usar. Você é responsável por respeitar os direitos autorais e os termos da plataforma de origem.

Estude e adapte coreografias. Traga seus próprios personagens, cenário e falas.

## Créditos

A ideia de uma revisão de conteúdo separada veio da [seedance-2.0](https://github.com/Emily2040/seedance-2.0), de Iamemily2050 (MIT). O texto daqui é original.

## Licença

[MIT](LICENSE)

Criado por Ricardo Barbosa, Fric.
