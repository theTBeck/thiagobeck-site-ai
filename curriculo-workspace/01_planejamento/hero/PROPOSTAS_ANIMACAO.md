# Animação dos textos da Hero — três propostas

Pesquisa e planejamento: 2 de novembro de 2026.

Objetivo: apresentar Thiago Beck como diretor criativo de IA, diretor de fotografia e VFX Supervisor, com o reel em destaque. A composição atual usa Barlow Condensed e Manrope, textos brancos em caixa alta e tamanhos já ampliados em 15%.

Status: opção A — Revelação cinematográfica — aprovada e aplicada à landing page em 2 de novembro de 2026. As outras opções permanecem como referência. A demonstração da conversa é uma simulação da tipografia; não reproduz o reel.

## Evidência e interpretação

- IBM Design Language recomenda conduzir a atenção, organizar ações em sequência e reduzir a complexidade do movimento quando a composição já é visualmente densa. Aplicação proposta: uma entrada breve, seguida de texto estável sobre o reel. [Tips and techniques](https://www.ibm.com/design/language/animation/tips-and-techniques/) e [Classic principles](https://www.ibm.com/design/language/animation/classic-principles/).
- A Pentagram documenta o uso de motion graphics e títulos para estabelecer o tom de uma narrativa, incluindo os títulos de Saturday Night Live sob a direção de Emily Oberman. É uma referência de direção de arte, não uma comprovação de desempenho comercial das propostas abaixo. [Motion Graphics & Film](https://www.pentagram.com/motion-graphics-film).
- O guia de animação do web.dev, de Kayce Basques e Rachel Andrew, recomenda priorizar transform e opacity e examinar o custo das outras propriedades. A fluidez precisa ser medida com o vídeo tocando. [Guia técnico](https://web.dev/articles/animations-guide).
- A documentação oficial do GSAP descreve máscaras por linha/palavra, entrada escalonada, atualização das linhas após carregamento das fontes ou mudança de largura e cuidados com leitores de tela. Isso demonstra viabilidade técnica, não superioridade estética. [SplitText](https://gsap.com/docs/v3/Plugins/SplitText/) e [Tween/stagger](https://gsap.com/docs/v3/GSAP/Tween/).
- O W3C diferencia animações automáticas de animações iniciadas por interação. O critério 2.2.2 abrange movimento automático por mais de cinco segundos apresentado junto a outro conteúdo; o 2.3.3, de nível AAA, trata de movimento não essencial disparado por interação. As entradas propostas terminam em menos de dois segundos; a preferência por movimento reduzido será respeitada. Isso não constitui auditoria de conformidade da página inteira. [2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide) e [2.3.3](https://www.w3.org/WAI/WCAG21/Understanding/animation-from-interactions).

Os nomes, tempos e movimentos abaixo são propostas criativas específicas para este projeto. Não há teste com o público da página que comprove qual gera mais contatos.

## A — Revelação cinematográfica — recomendada

O nome surge de baixo para cima, por trás de uma máscara fixa em cada linha. THIAGO entra primeiro; BECK acompanha com cerca de 100 ms de diferença. A desaceleração é firme e suave. A frase IMAGEM COM NARRATIVA entra em seguida; funções e disciplinas completam a apresentação por linha.

- Duração total de referência: 1,4 s.
- Nome: aproximadamente 750 ms por linha; deslocamento de uma linha até sua posição original.
- Frase: 550 ms; início em 450 ms.
- Disciplinas: 450 ms; início em 650 ms.
- Demais textos: entrada discreta de 350 ms.
- Impressão pretendida: abertura de filme, presença e precisão.
- Ponto de atenção: testar máscaras para não cortar acentos e caracteres nos três idiomas.
- Base: princípios de encenação e sobreposição temporal da IBM; máscaras documentadas pelo GSAP.

## B — Foco de lente

THIAGO BECK parte de uma leve desfocagem e de uma escala de 102%, adquirindo nitidez enquanto chega à escala final. A frase acompanha com atraso. As funções e disciplinas aparecem por opacidade, com movimento mínimo.

- Duração total de referência: 1,5 s.
- Nome: 1 s; desfoque proposto de 3 px até zero, escala 1,02 até 1.
- Frase: 800 ms; início em 350 ms.
- Demais textos: 450 ms; início em 650 ms.
- Impressão pretendida: fotografia, controle de foco e atmosfera.
- Ponto de atenção: o desfoque pode aumentar o custo de renderização e reduzir a legibilidade durante a transição. No celular, a versão proposta usa apenas opacidade e escala, sem desfoque. Validar com o reel tocando.
- Base: a associação visual com foco é uma decisão criativa; as cautelas de desempenho vêm do web.dev.

## C — Montagem tipográfica

O nome se constrói em caracteres com pequenos deslocamentos horizontais. IMAGEM / COM / NARRATIVA entram como três unidades. CINEMA PUBLICITARIO / VFX / 3D / INTELIGENCIA-ARTIFICIAL / WEB / STIL-IMAGE aparecem em sequência, mantendo todas as disciplinas visíveis ao final.

- Duração total de referência: 1,2 s.
- Nome: 320 ms por caractere, intervalo de 25 ms.
- Frase: 300 ms por palavra, intervalo de 60 ms; início em 350 ms.
- Disciplinas: 300 ms por unidade, intervalo de 65 ms; início em 550 ms.
- Impressão pretendida: publicidade, montagem e repertório digital.
- Ponto de atenção: é a opção mais movimentada sobre um reel que já tem cortes. Usar somente na entrada, sem repetição contínua.
- Base: uso de títulos para comunicar tom narrativo na Pentagram; escalonamento documentado pelo GSAP.

## Comportamento comum proposto

1. Uma execução quando a Hero entra em cena; rolar para baixo e voltar não repete a abertura.
2. Menu, idiomas e controles de áudio/pausa ficam disponíveis desde o início. Não criar tela de espera.
3. Manter a composição final, cores, caixa alta, tamanho e conteúdo aprovados.
4. Não sincronizar com a música: a entrada precisa funcionar também com o áudio desativado.
5. Recalcular as quebras de linha para português, inglês e italiano. Não animar larguras nem tamanhos de fonte durante a entrada.
6. Com movimento reduzido, mostrar imediatamente o texto na posição final.
7. Texto permanece acessível, selecionável e visível se a animação falhar. Dividir caracteres apenas na camada visual, preservando a leitura contínua para tecnologias assistivas.

## Implementação concluída

A opção A foi implementada com GSAP/SplitText, mantendo texto branco, caixa alta e os tamanhos aprovados. A entrada termina em aproximadamente 1,4 s. Menu, idiomas, explorar filmes e controles do reel permanecem disponíveis. Ao terminar ou mudar a largura, as máscaras temporárias são removidas e o texto volta à quebra de linha nativa. A preferência por movimento reduzido mostra diretamente a composição final.

A revisão incluiu computador, tablet, celulares de 390 e 320 px, português/inglês/italiano, troca de idioma durante a entrada, mudança de largura durante a entrada, movimento reduzido, menu por teclado e controles de áudio/pausa. Registro: `../../06_revisao/HERO_REVELACAO_CINEMATOGRAFICA.md`.
