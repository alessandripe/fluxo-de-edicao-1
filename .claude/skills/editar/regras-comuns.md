# Regras comuns das skills editar-*

Lidas uma vez por sessão por todas as skills de edição. Mudou uma regra geral? Mude aqui.

- Ferramentas: `meu-fluxo/` neste repositório (scripts em `meu-fluxo/scripts/`, Parte 4 fixa em `meu-fluxo/parte4/`, perfil em `meu-fluxo/perfil/`). Cópia da Parte 4 no PC: `D:\Edição de videos\_ferramentas\`.
- Vídeos: `D:\Edição de videos\` no PC do Fellipe. **Cada vídeo tem a sua pasta**: `D:\Edição de videos\<produto-em-minusculas-com-hifen>\`. O Claude cria a pasta na etapa iniciar.
- Arquivos do Claude ficam em `<pasta do vídeo>\_CLAUDE\` (vídeos baixados, recortes, plano, estado). Entregas (`<produto>_v01.mp4`, `_v02`…) ficam na raiz da pasta do vídeo.

## 1. Conversa e segurança
- Falar com o Fellipe em português, curto, sem jargão. Ele não é editor e não usa programa de edição: revisa assistindo o MP4.
- Nunca mover, renomear ou apagar arquivos dele. Nunca sobrescrever uma entrega: sempre versão nova (`_v02`, `_v03`).
- Uma etapa por vez. Não encadear etapas sem o "sim" dele.

## 2. Onde o trabalho roda
- **Neste projeto (nuvem):** ler arquivos do PC com `device_stage_files` (pastas aprovadas: `D:\Edição de videos`, `~/Downloads` só leitura) e gravar com `device_commit_files` (arquivo até 25 MB; salvar antes em `/mnt/project-files/`). Renderizar no container (ffmpeg, python3, `pip install "rembg[cpu]"` se faltar).
- **Shopee:** abrir no **Chrome dele** (Claude in Chrome). O navegador embutido do app cai na tela de login. Os vídeos vêm de `down-bs-br.vod.susercontent.com`, que o container não alcança: baixar pelo Chrome (ver `editar-produto`).
- No PC dele, rodando o Claude Code local, os mesmos scripts funcionam se tiver Python, FFmpeg e rembg (ainda não instalados; conferir antes).

## 3. Formato (regras técnicas firmes)
- Vertical 9:16, 720x1280, 24 fps (o Veo entrega 24 fps; os vídeos da Shopee vêm em 25 e são convertidos). **Até 30 s no total.**
- Área segura do TikTok e da Shopee: nada essencial nos 15% de baixo (legenda do post), na faixa da direita (botões) nem colado nas bordas. Texto e legenda entre 15% e 60% da altura.
- Som final perto de -14 LUFS, pico abaixo de -1 dB. **Sem música no vídeo**: o Fellipe põe a música no app do TikTok ao postar (música liberada, sem problema de direito autoral).

## 4. Honestidade do produto
- Só mostrar o que o produto do link dele faz. Vídeos de outras lojas podem mostrar outra variação (ex.: cortina RGB colorida quando a dele é só branca): usar só os trechos que batem com o anúncio dele.
- **Não pôr preço no vídeo** (muda toda hora). Números do produto (metros, modos, ponteiras) vêm do anúncio dele, nunca chutados.
- Ele é afiliado Shopee; usar vídeo do anúncio e de compradores é parte do combinado com ele.

## 4b. Regras da Shopee Vídeos (vídeo removido em 12/12/2026)
A Shopee removeu a cortina porque o vídeo e a legenda falavam de "mais achadinhos no grupo". Na Shopee, o vídeo só pode promover **o produto do anúncio vinculado**.
- **Duas versões de cada vídeo:** `<produto>_vNN_shopee.mp4` (Parte 4 sem voz, legenda "TOCA NO PRODUTO / AQUI EMBAIXO!", `"sem_voz": true` no plano) e `<produto>_vNN_tiktok.mp4` (Parte 4 normal, com o grupo e o link no perfil).
- Na Shopee: nada de grupo, perfil, "mais achadinhos" ou outros produtos, nem no vídeo nem na legenda do post.
- Preferir vídeos do **próprio anúncio vinculado** (o link de afiliado dele). Vídeo de outra loja só se for claramente o mesmo produto (mesmo modelo, cor e acessórios).

## 5. Estado do vídeo
`_CLAUDE/projeto.json` guarda: produto, links, preço, benefícios, arquivos das Partes 1 e 3, trechos escolhidos, plano de montagem e o status de cada etapa (`pendente`, `aguardando_aprovacao`, `concluido`, `nao_precisa`). É pequeno: pode ler inteiro. Pendências (pedidos ainda não aplicados) ficam em `"pendencias": []`.

## 6. Caderno de aprendizados (`_CLAUDE/aprendizados.md`)
Toda correção ou preferência que vale para outros vídeos vira uma linha: `- [ ] <etapa> · <o que foi pedido> · <dd/mm>`. Ajuste só deste vídeo não entra. Anotar não é mudar: as skills só mudam quando o Fellipe pedir ("aplica os aprendizados"), e aí o Claude propõe onde cada linha entra, ele aprova, e a linha vira `[x] → onde entrou`.

## 7. Fechar uma etapa
Quando ele aprovar: marcar `concluido`, dizer quantos aprendizados ficaram anotados e perguntar se segue para a próxima.
