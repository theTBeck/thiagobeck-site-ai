# Thiago Beck — portfólio e currículo

Versão local para revisão, construída após a aprovação do planejamento. HTML, CSS, JavaScript e React apresentam o portfólio; Python valida o conteúdo, gera os três currículos e serve a versão compilada.

## Abrir a prévia

Execute `ABRIR-PREVIA.ps1` com o PowerShell. O arquivo encontra o Python disponível, inicia a página apenas neste computador e abre `http://127.0.0.1:4173/pt/`. A pasta `dist` já contém a versão compilada. Não é necessário instalar pacotes para apenas visualizar.

Para desenvolvimento: `npm run dev`. Para atualizar a versão compilada: `npm run build`.

## Conteúdo implementado

- Interface e fichas em português brasileiro, inglês e italiano; rotas `/pt/`, `/en/` e `/it/`.
- Mega menu, seleção por processo, player, fichas de seis projetos e acervo pesquisável de 31 obras.
- Seções Food, Packshots e Entretenimento, com RAM Monster nas duas últimas; 16 áreas de atuação.
- Trajetória, longas com crédito de assistência de câmera, ferramentas, livro, site e contato.
- Currículo em texto nos três idiomas, disponível para baixar.
- Capas reais, vídeos originais carregados sob demanda, fontes locais, navegação por teclado e respeito à preferência de movimento reduzido.

## Arquivos principais

- `src/content.js`: textos, traduções, créditos, links e categorias.
- `src/main.jsx`: componentes e navegação.
- `src/style.css`: composição e adaptação às telas.
- `public/media`: seis filmes, seis capas e a capa do livro.
- `scripts/prepare.py`: validação de mídia e geração dos currículos.
- `scripts/serve.py`: servidor Python local, com suporte a avanço e retorno no vídeo.
- `../03_reel/analise/asset_manifest.json`: origem, hashes e características dos arquivos.

## Revisão e publicação

O site ainda não foi publicado. A compilação inclui `noindex` e `robots.txt` bloqueando indexação enquanto está em revisão. O endereço público, hospedagem, URLs canônicas e mapas de idioma serão configurados na publicação.

A abertura usa o reel de direção de fotografia solicitado pelo autor: cópia integral de `reel_v1_capcut_ritchie_1080p.mp4`, o mesmo arquivo em uso no site CINE BECK. Origem e hash estão registrados em `../03_reel/direcao-de-fotografia/origem.json`. Após a nova revisão, os textos da hero e do cabeçalho sobre ela são brancos; o nome principal foi reduzido em 10% em todos os tamanhos de tela. A legenda junto ao controle de som foi removida. O botão MENU tem identificação visível, animação suave e estado de fechamento, respeitando a preferência de movimento reduzido.

O autor decidiu montar pessoalmente o novo reel. A proposta anterior em `../03_reel/analise/SELECAO_PRELIMINAR.md` é apenas um registro histórico; não executar nova montagem. O trabalho atual é exclusivamente na landing page.

A seção **Produtos** vem imediatamente após a hero, antes dos trabalhos. São 54 produtos, em oito categorias, incluindo quatro linhas de desenvolvimento sob consulta. Os textos ficam em `src/products.js`; a interface está em `src/ProductsSection.jsx` e `src/products.css`. A navegação principal e o mega menu dão acesso ao catálogo. Cada entrega abre uma conversa de WhatsApp com o assunto preenchido, sem enviar mensagem automaticamente.

A pesquisa, as fontes e a proposta ficam em `../01_planejamento/produtos/`, fora da pasta pública. Para validar traduções, categorias e referências e atualizar o catálogo de revisão: `node scripts/export-products.mjs`.

Após solicitação explícita do autor, o reel da hero inicia em autoplay, inclusive quando a preferência de movimento reduzido está ativa. A página tenta tocar a trilha original; se o navegador rejeitar a reprodução audível, passa automaticamente à reprodução sem som e exibe “Ativar som”. O visitante pode ligar e desligar a trilha, ou pausar o vídeo. Não foram alteradas configurações do navegador. O som automático depende da política do navegador, conforme a [documentação de autoplay](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay).

Os créditos detalhados dos seis destaques foram confirmados pelo autor. As outras obras do acervo mantêm uma indicação genérica, sem atribuir funções ainda não confirmadas. RAM Monster é autoral e está em desenvolvimento. A avaliação editorial da Appris não foi incluída; o dossiê privado fica fora da pasta pública.

Os filmes de Jeep e Steve têm aproximadamente 89 MB cada. São carregados apenas ao abrir o respectivo projeto. Uma futura publicação poderá usar derivados de distribuição ou hospedagem de vídeo, preservando os originais.

## Encerrar a prévia

Execute `PARAR-PREVIA.ps1`. O encerramento verifica a identidade do processo salvo antes de pará-lo.
