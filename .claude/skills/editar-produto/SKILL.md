---
name: editar-produto
description: "Acha e baixa os vídeos reais do produto na Shopee (anúncio e compradores) e escolhe os trechos da Parte 2 e dos fundos das Partes 3 e 4. Use em /editar-produto, depois do iniciar."
---

# editar-produto

Entrega os trechos de vídeo real do produto. Não monta o vídeo.

- **Lê:** links e variações do `projeto.json`.
- **Escreve:** vídeos baixados em `<pasta>\_CLAUDE\shopee-<loja>-<anuncio|comprador N>.mp4`; bloco `"trechos"` no `projeto.json`.
- **Próximo passo:** `/editar-montagem`.

## Baixar da Shopee (testado em 12/2026)
1. Use o **Chrome dele** (Claude in Chrome). Abra o produto pela URL limpa `https://shopee.com.br/product/<shopid>/<itemid>` (do link `…-i.<shopid>.<itemid>` ou `/product/<shopid>/<itemid>`).
2. Role a página até o fim devagar (avaliações carregam por rolagem). Depois, por JavaScript, liste `document.querySelectorAll('video')` (src, duração, tamanho) e `performance.getEntriesByType('resource')` filtrando `.mp4`.
   - `…/mms/br-11110105-…mp4` costuma ser o **vídeo do anúncio**; `br-11110103-…` são **vídeos de compradores**.
   - Logo depois de navegar, o JavaScript pode dar erro de outra extensão: tente de novo.
3. Baixe **um arquivo por carregamento de página**: `fetch(url) → blob → <a download="cortina-shopee-loja1-comprador1.mp4">.click()`. O Chrome bloqueia o segundo download seguido na mesma página: recarregue a página entre um e outro.
4. Os arquivos caem em `C:\Users\felli\Downloads` (pasta aprovada, só leitura). Leia com `device_stage_files` e grave uma cópia em `<pasta>\_CLAUDE\` com `device_commit_files`. Não apague nada do Downloads.
5. Tente pelo menos 2 vídeos (o Fellipe pediu "dois ou mais"): anúncio + comprador, de lojas diferentes se precisar.

## Escolher os trechos
- Faça uma folha de quadros de cada vídeo (`ffmpeg … fps=1/2,scale=-2:240,tile=8x2`) e olhe antes de escolher.
- **Parte 2 (5 a 8 s):** começar com algo real e rápido (~1,5 s de compradora abrindo ou segurando o produto) e depois o momento "uau" do anúncio (acendendo, funcionando). Corte no movimento.
- **Fundo da Parte 3:** trecho que combine com a fala (ex.: o cabo USB quando o mascote fala do carregador).
- **Fundo da Parte 4:** o produto bonito, funcionando.
- **Só o que o produto dele faz.** Ex.: o anúncio da cortina tinha modo colorido RGB e o produto dele é só branco: usar só os trechos brancos.
- Vídeo quadrado ou horizontal vira tela cheia com recorte central 9:16: confira se o produto continua no quadro.

## Resumo no chat
Quais vídeos baixou (de qual loja), os trechos escolhidos com uma frase do porquê, e qualquer cuidado (variação diferente, vídeo fraco). Marque `aguardando_aprovacao`; com o "ok", `concluido`.

## Regras comuns
Leia `.claude/skills/editar/regras-comuns.md` uma vez por sessão.
