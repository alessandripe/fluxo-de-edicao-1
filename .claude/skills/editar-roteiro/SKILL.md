---
name: editar-roteiro
description: "Sugere os prompts do Veo para as Partes 1 (gancho) e 3 (explicação) do vídeo de produto, no estilo do mascote caipira do Fellipe. Opcional: ele mesmo costuma escrever. Use em /editar-roteiro ou quando ele pedir ajuda com o roteiro ou os prompts."
---

# editar-roteiro

Etapa opcional. O Fellipe escreve e gera as Partes 1 e 3 no Veo; aqui o Claude só sugere, se ele pedir. Se ele disser que já tem, marque `nao_precisa`.

- **Lê:** briefing do `projeto.json`, `meu-fluxo/perfil/mascote.md`.
- **Escreve:** `_CLAUDE/roteiro.md` com os dois prompts.
- **Próximo passo:** o Fellipe gera no Veo e coloca na pasta; depois `/editar-produto`.

## Ofício
- Parte 1 (gancho, ~8 s de fala): surpresa + um problema ou benefício que chama atenção (sem falar preço: ele muda) nos 2 primeiros segundos. Cenário escuro e aconchegante, o mascote com uma caixinha, estalo de dedos no fim. **Sem texto na tela** (o texto vem na montagem).
- Parte 3 (explicação, ~7 s de fala): dois benefícios concretos do anúncio, com gesto (contar nos dedos, mostrar o cabo). **Fundo azul** (`solid bright blue chroma key background`), nunca verde: a camisa do mascote é xadrez verde.
- Falas curtas, sotaque caipira, "Ô sô", "cumpadi", números falados como a pessoa fala ("vinte e oito real").
- Somadas as 4 partes, até 30 s. A Parte 4 ocupa ~7 s e o produto 5 a 8 s, então as Partes 1 e 3 juntas devem ter no máximo ~16 s de fala.

## Modelo de prompt
Veja `meu-fluxo/perfil/mascote.md` (os prompts da cortina LED são o exemplo aprovado).

## Regras comuns
Leia `.claude/skills/editar/regras-comuns.md` uma vez por sessão.
