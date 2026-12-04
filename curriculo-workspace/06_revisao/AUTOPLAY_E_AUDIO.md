# Autoplay e áudio da hero — 31/10/2026

Pedido implementado: início automático do reel e controle visível para desabilitar ou reativar a trilha original. Arquivo de vídeo e montagem preservados.

- Reprodução inicial tenta áudio ligado. Em rejeição `NotAllowedError`, repete a reprodução com áudio silenciado.
- Botão com ícone e rótulo “Ativar som” / “Desativar som”; traduções em inglês e italiano.
- Controle de pausa continua disponível. O vídeo pausa ao sair da área visível ou quando uma ficha de projeto é aberta, evitando trilhas simultâneas.
- A nova solicitação de autoplay substitui a configuração anterior de abertura estática para movimento reduzido. As demais animações continuam respeitando essa preferência.
- Compilação concluída. No navegador de revisão, após recarga e sem clicar no player: `autoplay=true`, `paused=false`, mídia pronta e tempo avançando. O navegador bloqueou a tentativa inicial com som; a alternativa silenciada iniciou automaticamente.
- Clique em “Ativar som”: `muted=false`, vídeo continuou rodando. Clique em “Desativar som”: `muted=true`, vídeo continuou rodando.
- Tela de 390 × 844: botão totalmente visível, sem transbordamento horizontal e sem sobreposição entre os controles e o texto principal.

Não é possível garantir autoplay audível para todos os visitantes: a permissão pertence ao navegador. Fontes oficiais consultadas: [MDN](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay) e [Chrome for Developers](https://developer.chrome.com/blog/autoplay/). Nenhuma proteção ou preferência do navegador foi alterada.
