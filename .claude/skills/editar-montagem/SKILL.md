---
name: editar-montagem
description: "Monta o vídeo de produto de até 30 s: recorta o mascote das Partes 3 e 4, junta as 4 partes, põe o nome do produto, legendas, whoosh e plim, e entrega o MP4 na pasta do vídeo. Use em /editar-montagem, depois do produto."
---

# editar-montagem

Junta tudo e entrega um MP4 para o Fellipe assistir. Revisão é pelo chat ("no 0:12 corta antes", "legenda errada no 0:15").

- **Lê:** `projeto.json` (partes, trechos), `meu-fluxo/perfil/mascote.md`, `meu-fluxo/parte4/parte4.json`.
- **Escreve:** `_CLAUDE/parte3_alpha.webm`, `_CLAUDE/plano_vNN.json`, entrega `<pasta>\<produto>_vNN.mp4`.
- **Próximo passo:** `/editar-entrega`.

## Scripts (em `meu-fluxo/scripts/`)
| Script | O que faz | Cuidado |
|---|---|---|
| `recortar_mascote.py <video> <saida.webm>` | Tira o fundo do mascote quadro a quadro com IA (rembg `isnet-anime`), ~1 s por quadro na CPU (10 s de vídeo ≈ 4 min; rode em segundo plano). Vídeo horizontal do Veo: acha sozinho o painel nítido do meio (não é 9:16; na Parte 4 foi x=360..910) e esmaece as laterais; confira o recorte e, se errar, passe `--painel x0,x1`. | **Nunca usar chroma key**: a camisa xadrez verde some junto. Para ler o WebM com alpha no ffmpeg, `-c:v libvpx-vp9` antes do `-i`. |
| `montar.py <plano.json> <saida.mp4>` | Monta as partes, recorte 9:16, mascote por cima do fundo, textos, legendas, whoosh nas trocas e "plim" 1,9 s depois do início do produto. Normaliza o som em -14 LUFS. Mostra a duração e onde cada parte começa. | Tempos de "cena" e "mascote" são do arquivo original. Ponha as legendas **dentro de cada parte**, com tempo relativo ao início da parte já cortada (assim não erra se uma parte mudar de tamanho). |
Exemplos: `meu-fluxo/exemplos/plano-escova-eletrica.json` (formato atual, legendas por parte) e `plano-cortina-led.json` (aprovado).

## Passo a passo
1. Leia as Partes 1 e 3 do PC (`device_stage_files`). Confira com `ffprobe` (720x1280, 24 fps, ~10 s).
2. Recorte o mascote da Parte 3 com `recortar_mascote.py` (em segundo plano). Se a Parte 3 vier com fundo azul ou de cenário, igual funciona.
3. **Tirar as sobras do Veo:** o Veo põe ~1,5 s parado no começo e uma cena parada no fim. Ache onde a fala começa e termina pelo nível de áudio (`astats` com `highpass=f=300,lowpass=f=3000`, picos acima de ~-25 dB são fala; o fundo musical do Veo fica perto de -40) e deixe ~0,3 s antes e ~0,4 s depois. Não corte palavra.
4. Monte o plano: Parte 1 (cena) → Parte 2 (produto + textos) → Parte 3 (mascote no canto, `altura` 794) → Parte 4 (de `parte4.json`: centro, `altura` 780). Some as durações: **até 30 s**. Se passar, encurte primeiro a Parte 2 (mínimo 5 s), depois as sobras.
5. **Texto da Parte 2:** só o nome curto do produto (62 px, branco, y 0,18). **Sem preço** (decisão do Fellipe, 12/2026: o preço muda e o vídeo fica velho).
6. **Legendas:** a fala vem do prompt do Veo (`roteiro.md` ou o que o Fellipe mandou). Maiúsculas, até ~3 palavras ou ~18 caracteres por vez (mais que isso estoura a largura), uma linha, branco 60 px com contorno preto. Posição: logo abaixo do queixo do mascote (Parte 1: y 0,47; Partes 3 e 4: y 0,30–0,33, acima do mascote). Tempo de cada bloco pela fala (pausas no nível de áudio). Parte 4: copie `legendas_relativas` de `parte4.json` para a parte 4 do plano. Avise que o texto veio do prompt e que, se o Veo falou diferente, ele corrige.
7. Rode `montar.py`, gere uma folha de 4 quadros e confira: legenda dentro da tela, mascote inteiro, nada nos 15% de baixo.
8. Grave a entrega com versão nova (`_v01`, `_v02`) na pasta do vídeo e mande no chat.

## Revisão
Ajuste só o que ele citou, gere versão nova, anote no caderno o que vale para outros vídeos.

## Regras comuns
Leia `.claude/skills/editar/regras-comuns.md` uma vez por sessão.
