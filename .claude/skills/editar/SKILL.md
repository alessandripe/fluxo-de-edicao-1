---
name: editar
description: "Ponto de entrada da edição dos vídeos de produto do Fellipe (Shopee e TikTok, mascote caipira do Veo + vídeo real do produto). Mostra em que etapa o vídeo está e abre a etapa certa. Use em /editar, quando ele disser 'vamos editar o vídeo do <produto>', mandar links da Shopee para um vídeo novo, ou perguntar em que pé está um vídeo."
---

# editar

Fluxo: **iniciar → roteiro (opcional) → produto → montagem → entrega**

Estrutura de todo vídeo (até 30 s):
1. **Parte 1, gancho:** mascote no Veo, feito pelo Fellipe a cada vídeo.
2. **Parte 2, produto real (5 a 8 s):** trechos do anúncio e de compradores, baixados pelo Claude dos links da Shopee.
3. **Parte 3, explicação:** mascote no Veo, feito pelo Fellipe, sem fundo, no canto, por cima do produto.
4. **Parte 4, CTA:** fixa, reaproveitada de `meu-fluxo/parte4/`, por cima do produto.

Antes de tudo, leia `regras-comuns.md` (nesta pasta), uma vez por sessão.

## /editar
1. **Qual vídeo?** Se ele não disse, liste as pastas em `D:\Edição de videos\` (menos `_ferramentas`) e pergunte. Vídeo novo (produto que ainda não tem pasta): abra a `editar-iniciar`.
2. **Status:** leia `<pasta>\_CLAUDE\projeto.json` e mostre em poucas linhas: etapas, o que falta (ex.: "faltam as Partes 1 e 3 do Veo"), pendências e aprendizados anotados.
3. **Próximo passo:** diga qual é e pergunte se segue. Etapa aguardando revisão continua sendo a mesma etapa, nunca pular.
4. Uma etapa por vez.

## /editar aprendizados
Siga a seção 6 das regras comuns.

## Regras
- Esta skill não edita: só mostra o status e abre a etapa.
- Nunca mover, renomear ou apagar arquivos do Fellipe.
