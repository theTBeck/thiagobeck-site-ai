# Hero — Revelação cinematográfica

Concluído em 2 de novembro de 2026, após autorização de Thiago Beck para executar a recomendação.

## Resultado

- THIAGO e BECK entram de baixo para cima, por máscaras de linha, com intervalo de 100 ms.
- Funções, frase e especialidades completam a entrada. Duração programada: 1,4 s.
- Entrada única por visita. Trocar de idioma mantém o texto estável, sem repetir o efeito.
- Textos brancos, caixa alta, fontes e tamanhos previamente ampliados em 15% preservados.
- Nome acessível como uma única expressão; parágrafos preservam leitura contínua durante a divisão visual temporária.
- Máscaras e estilos temporários são removidos ao terminar, ao mudar a largura ou ao ativar movimento reduzido.
- Carregamento lento de fontes, foco no conteúdo e interrupções encerram a entrada com o texto visível.
- Reel, conteúdo dos filmes, controles de som/pausa e seção Produtos logo após a hero preservados.

## Verificações realizadas

| Verificação | Resultado observado |
|---|---|
| Build da interface e rotas /pt/, /en/, /it/ | Aprovado |
| Catálogo | 3 idiomas, 6 projetos, 12 mídias, 31 itens de acervo e 16 categorias validados |
| Produtos | 54 produtos, 8 categorias, 3 idiomas completos e 33 referências validados |
| Entrada com preferência normal simulada na página isolada de revisão | waiting → playing → complete; 1.408 ms entre os dois últimos estados no ensaio desktop |
| Entrada em 390 px | Concluída; máscaras removidas e texto visível |
| Idioma alterado durante a entrada | Inglês completo, sem texto antigo nem máscaras residuais |
| Movimento reduzido ativado durante a entrada | Interrupção imediata; observado encerramento aos 120 ms |
| Largura alterada durante a entrada | Interrupção e restauração das quebras nativas; observado encerramento aos 100 ms |
| Produção com movimento reduzido | Composição final imediata, sem máscaras temporárias |
| PT, EN e IT em desktop e celulares | Textos corretos e sem rolagem horizontal |
| Tablet de 1.000 px | Nome e texto lateral separados, sem sobreposição |
| Celular de 390 px | 25 px de intervalo entre conteúdo principal e controles inferiores |
| Celular de 320 px | Sem rolagem horizontal nos três idiomas após correção do título Food |
| Menu e Escape | Abre, fecha e restaura foco |
| Som e pausa | Ativar/desativar áudio e pausar/retomar confirmados pelo estado do vídeo |
| Console da prévia final | Nenhum erro capturado |

A prévia de produção respeita a preferência de movimento reduzido atualmente informada pelo navegador de revisão. O caminho com movimento foi exercitado por `05_site/qa/hero-motion.html`, uma entrada separada de desenvolvimento que usa a aplicação real e simula a preferência apenas nessa página. Esse arquivo não integra a compilação de produção. Nenhuma preferência do sistema ou navegador foi alterada.

Os tempos acima são observações locais, não um benchmark de desempenho nem uma auditoria completa de acessibilidade. Não foram feitas promessas de conversão comercial.

## Ajuste responsivo encontrado na revisão

O título italiano DESIDERIO, na seção Food, ultrapassava a tela de 320 px e criava rolagem lateral em toda a página. Foi aplicado um tamanho fluido apenas abaixo de 370 px e limitado o mínimo da coluna. Conteúdo e composição das demais larguras preservados.

## Arquivos e evidências

- `05_site/src/HeroTypography.jsx` — marcação da hero.
- `05_site/src/useHeroEntrance.js` — sequência e interrupções.
- `05_site/src/hero.css` — máscaras sem mudar o tamanho tipográfico aprovado.
- `05_site/src/main.jsx` — integração e controle de execução única.
- `05_site/src/style.css` — encaixe do título Food em telas estreitas.
- `05_site/package.json` e lockfile — GSAP 3.15.0 fixado.
- `06_revisao/hero-revelacao-cinematografica.jpg` — composição final no desktop.
- `06_revisao/hero-revelacao-mobile.jpg` — composição final no celular.

Fontes e justificativas de design registradas em `01_planejamento/hero/PROPOSTAS_ANIMACAO.md`. Prévia local: http://127.0.0.1:4173/pt/. Não houve publicação externa.
