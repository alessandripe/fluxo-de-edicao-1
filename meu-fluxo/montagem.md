# Montagem do fluxo de edição (Fellipe)

Fase atual: 6 (teste feito com a cortina LED) · Atualizado em 13/12/2026

## Ambiente
- Trabalho roda neste projeto do Claude (nuvem), lendo e gravando no PC Windows do Fellipe pelas pastas aprovadas (`D:\Edição de videos`, `~/Downloads` só leitura) e usando o Chrome dele para a Shopee.
- No container: ffmpeg, python3, rembg (`pip install "rembg[cpu]"`, modelo `isnet-anime` baixado do GitHub). CPU, 4 núcleos.
- PC dele: Python, FFmpeg e GPU ainda não conferidos (só necessário se ele quiser rodar o Claude Code local).

## Decisões
- Revisão: vídeo pronto (sem programa; ele tem Filmora mas não usa).
- Tipo e formato: vídeo de produto de afiliado Shopee, para TikTok e Shopee. 9:16, 720x1280, 24 fps, até 30 s.
- Estrutura: Parte 1 gancho (Veo, ele faz) → Parte 2 produto real (Claude baixa dos links, 5–8 s) → Parte 3 explicação (Veo, ele faz, mascote no canto sobre o produto) → Parte 4 CTA fixa (reaproveitada).
- Pastas: uma pasta por vídeo em `D:\Edição de videos\<produto>\`, arquivos do Claude em `_CLAUDE\`; ferramentas em `meu-fluxo/` (repo) e `D:\Edição de videos\_ferramentas\`.
- Transcrição: não precisa (a fala vem do prompt do Veo). Tempo das legendas pelo nível de áudio.
- Processamento: recorte do mascote na CPU (~1 s/quadro), montagem ffmpeg libx264 na CPU.
- Animação: as cenas do mascote (Veo) são a animação. Texto de nome e preço na Parte 2.
- Câmera: não usa.
- Som: voz do Veo; whoosh nas trocas e "plim" (sintetizados); música ele põe no app do TikTok.
- Legendas: sim, maiúsculas, branco com contorno, até ~3 palavras, abaixo do queixo.
- Nomes: skill mestra `/editar`; etapas `editar-iniciar`, `editar-roteiro`, `editar-produto`, `editar-montagem`, `editar-entrega`.

## Perfil
- `perfil/mascote.md`: mascote caipira, prompts aprovados, visual de texto e legenda.

## Fluxo aprovado
1. iniciar — pasta do vídeo, links, preço e benefícios
2. roteiro (opcional) — prompts do Veo para as Partes 1 e 3
3. produto — baixa vídeos do anúncio e de compradores, escolhe os trechos
4. montagem — recorta o mascote, junta as 4 partes, textos, legendas, sons
5. entrega — versão final, legenda do post e hashtags

## Skills escritas
- [x] regras comuns · [x] editar · [x] editar-iniciar · [x] editar-roteiro · [x] editar-produto · [x] editar-montagem · [x] editar-entrega

## Pendências
- Parte 4 em 9:16 (a atual foi recortada de um vídeo 16:9). Quando chegar: `recortar_mascote.py` e atualizar `parte4/`.
- Primeiro vídeo inteiro pelo `/editar` (produto novo) para validar as skills.
