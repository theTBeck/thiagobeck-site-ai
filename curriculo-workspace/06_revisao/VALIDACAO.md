# Revisão da primeira versão — 31/10/2026

## Resultado

Página local criada em `05_site`. Prévia de produção disponível em `http://127.0.0.1:4173/pt/` enquanto o servidor local estiver ativo. `05_site/ABRIR-PREVIA.ps1` permite reabri-la.

## Verificações concluídas

- Compilação da aplicação React concluída sem erro.
- Conteúdo validado: três idiomas, seis projetos destacados, 12 arquivos principais de mídia, 31 obras elegíveis e 16 áreas de atuação.
- Currículos em texto gerados em PT, EN e IT.
- Rotas `/pt/`, `/en/` e `/it/` testadas com acesso direto e recarga. Título e idioma do documento acompanham a seleção.
- Teste HTTP do servidor Python: páginas e currículos disponíveis; avanço e retorno nos vídeos por intervalos exatos de bytes; intervalos inválidos rejeitados; listagem de diretórios e caminhos privados indisponíveis.
- Navegação conferida em telas de 1440 e 390 pixels; ausência de transbordamento horizontal nos estados verificados.
- Mega menu em italiano conferido no celular. Food, Packshots e Entretenimento possuem destinos próprios.
- Filtro Full AI retorna Cup Noodles e RAM Monster. Busca por Jeep retorna os dois títulos elegíveis do acervo.
- Ficha Jetour conferida com o crédito de direção criativa de IA e fotografia, técnica híbrida e cinco ferramentas informadas. Reprodução do vídeo iniciada pelo controle do player, com duração reconhecida.
- A preferência de movimento reduzido do navegador foi respeitada: abertura estática, com botão para iniciar o filme.
- Não foram registrados erros de console na navegação da versão compilada na porta 4173. Avisos de recarregamento do ambiente de edição da porta 5173 foram tratados no ciclo de desmontagem do React.
- Serasa ausente do catálogo público. Dossiê editorial privado não foi copiado para `public` nem `dist`.

## Materiais de revisão

- `abertura-desktop.jpg`: abertura da versão compilada.
- `abertura-mobile.jpg`: abertura em tela de celular.
- `portfolio-desktop.jpg`: galeria de trabalhos.
- `../03_reel/analise/SELECAO_PRELIMINAR.md`: proposta de trechos para aproximadamente 50 segundos.
- `../04_instagram/PRIMEIRAS_PECAS_PARA_REVISAO.md`: quatro rascunhos editoriais.

## Limites desta entrega

A publicação pública não foi feita. A abertura usa um vídeo identificado da Jetour; o reel exclusivo ainda não foi montado. A análise de seleção usa fotogramas distribuídos, com necessidade de conferir os trechos continuamente e escolher o som antes da edição final. O Instagram permanece sem alterações ou publicações. A menção à avaliação da Appris aguarda os documentos que o autor enviará.
