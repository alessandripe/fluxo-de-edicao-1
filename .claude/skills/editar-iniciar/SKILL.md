---
name: editar-iniciar
description: "Abre um vídeo novo de produto: cria a pasta do vídeo em D:\\Edição de videos, anota produto, links da Shopee, preço e benefícios. Use em /editar-iniciar ou quando o Fellipe mandar um produto novo para editar."
---

# editar-iniciar

Cria a pasta do vídeo e o briefing. Não baixa nem monta nada.

- **Lê:** o que o Fellipe mandar (nome do produto, links da Shopee, Partes 1 e 3 se já tiver).
- **Escreve:** `D:\Edição de videos\<produto>\_CLAUDE\projeto.json` e `aprendizados.md` vazio.
- **Próximo passo:** `/editar-roteiro` (se ele quiser ajuda nos prompts) ou `/editar-produto`.

## Passo a passo
1. Pegue o nome do produto e **os links da Shopee** (o primeiro é o link de afiliado dele: é o produto que ele vende; os outros são lojas do mesmo produto, para achar mais vídeos).
2. Nome da pasta: curto, minúsculo, com hífen (ex.: `cortina-led`). Se já existir, pergunte se é o mesmo vídeo ou um novo (`cortina-led-2`).
3. Crie a pasta gravando o `projeto.json` com `device_commit_files` (salvar antes em `/mnt/project-files/fluxo-edicao/<produto>/`).
4. Abra o **link dele** no Chrome e anote: título, preço, variações (cores, voltagem), números que importam (metros, modos, bateria) e 2 ou 3 benefícios fortes. Ver `editar-produto` para abrir a Shopee.
5. Partes 1 e 3: se ele já colocou os vídeos do Veo em `D:\Edição de videos\` ou na pasta do vídeo, anote o caminho de cada uma (ele costuma nomear por parte). Não mova os arquivos dele: só anote onde estão.
6. Mostre o briefing em 4 ou 5 linhas e marque `iniciar: concluido`.

## projeto.json (formato)
```json
{"produto":"Cortina LED 3 m","pasta":"cortina-led","links":["…"],"preco":"R$ 27,99",
 "variacoes":"branco quente ou frio (sem RGB)","beneficios":["3 metros","8 modos","liga no USB"],
 "partes":{"1":"D:/…/inicio.mp4","3":"D:/…/final.mp4","4":"meu-fluxo/parte4/parte4.json"},
 "etapas":{"iniciar":"concluido","roteiro":"pendente","produto":"pendente","montagem":"pendente","entrega":"pendente"},
 "pendencias":[]}
```

## Regras comuns
Leia `.claude/skills/editar/regras-comuns.md` uma vez por sessão.
