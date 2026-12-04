# Blender na produção de filmes com IA

Manual oficial 5.2 LTS consultado em 31/10/2026. O Blender instalado foi identificado na etapa anterior como 5.2.3 LTS. O objetivo aqui é planejar serviços, sem criar cenas nem executar renders.

## Papel na produção

Blender fornece controle de geometria, enquadramento, iluminação e composição. A geração de vídeo pode acontecer em outra ferramenta, recebendo imagens ou sequências preparadas em 3D. Usar IA para criar prompts ou scripts não torna automaticamente todo o filme Full AI. O Jetour foi confirmado como híbrido.

As combinações abaixo são propostas de processo. Os recursos nativos se apoiam no manual; resultados de integração com geradores externos dependem de testes por modelo. Não são garantia de continuidade perfeita.

| Técnica / etapa | Aplicação cinematográfica ou comercial | Relação com IA e condição |
|---|---|---|
| Pré-visualização 3D | Definir escala, posição de câmera, duração e movimento antes da produção | Renders guiam composição e geração; conservar a intenção de câmera na seleção das saídas. |
| Layout e storyboard | Montar cenas e testar enquadramentos | Imagens 3D podem servir como referências; storyboard e desenho de plano são entregas próprias. |
| Câmera e luz virtuais | Explorar lentes, profundidade de campo, reflexos e contraste | Aplicar direção de fotografia a cenas geradas ou híbridas; conferir diferenças entre referência e resultado. |
| Packshot 3D | Geometria de produto, materiais, giros e detalhes | Preservar rótulos/geometria em 3D quando a fidelidade for crítica e compor com fundos gerados. |
| Cenários e extensão de set | Construção de ambientes e elementos de fundo | Combinar 3D com imagens geradas; projeção de imagens e paralaxe têm limites de perspectiva/oclusão. |
| Animação e rigging | Movimento de objetos, personagens e câmera | Sequências podem orientar geradores ou ser usadas diretamente na montagem. Não implica uso de mocap já confirmado. |
| Procedural / Geometry Nodes | Repetições, cenografia, variações e sistemas de movimento | Geração de estrutura 3D repetível; automação por scripts depende do projeto. |
| Fluidos, fumaça e partículas | Pours, splashes, vapor, poeira e atmosfera | Útil para Food, bebidas, automotivo e entretenimento; escolher simulação ou geração conforme controle necessário. |
| Corpos rígidos, tecidos e deformações | Quedas, colisões, tecidos e elementos flexíveis | Controle físico com revisão artística; não confundir simulação com vídeo gerado por IA. |
| Tracking de câmera e objeto | Integrar elementos 3D à filmagem física | Resolver movimento e orientação da cena; depende da qualidade dos pontos de rastreamento. |
| Tracking de plano e máscaras | Substituir superfícies, acompanhar elementos e rotoscopia | Máscaras podem acompanhar o tracking; refinamento manual continua possível. |
| Composição por nós | Combinar filmagem, render e geração, ajustar cor, transparência e efeitos | Exportar camadas e sequências; integrar a imagem final mantendo controle das contribuições. |
| Passes de render | Separar informações para composição e ajustes | Cor, transparência, profundidade e dados auxiliares ajudam etapas posteriores; uso por IA externa exige compatibilidade. |
| Redução de ruído por aprendizado de máquina | Limpar renders com menos amostras | O Denoise usa Open Image Denoise. Dados de albedo e normal ajudam a preservar detalhes; poucos dados podem suavizar a imagem. |
| Montagem e entrega | Organizar tomadas e sequências, preparar saídas | Pode ser realizada no Blender ou em editor externo, conforme o fluxo escolhido. |
| Automação em Python | Organizar cenas, câmeras, materiais, nomes e processamento em lote | Scripts assistidos por Cursor/Claude/ChatGPT devem ser revisados e testados no arquivo de trabalho. Não pressupor add-ons instalados. |

## Sequência proposta para Jetour

Brief e referências → escolha de filmagem/3D/IA por plano → preparação das cenas e tomadas → gerações → seleção e continuidade → composição → edição e acabamento → versões.

Essa sequência é uma proposta de apresentação do processo. O autor confirmou os componentes e ferramentas, mas a ordem exata de execução de cada vídeo ainda deve ser descrita por ele.

## Sequência proposta para Food / Packshots

Produto e benefício → visual do alimento/textura → plano de luz e macro → escolher captação, simulação e geração → montagem de detalhes → plano final de produto e marca → versões de campanha.

Possíveis estudos futuros: bebida com condensação e pour; chocolate com brilho e quebra; macro de ingrediente com vapor; produto com embalagem e textura. Nenhum desses exemplos foi produzido nesta etapa. As imagens devem ser honestamente apresentadas como conceito quando não documentarem um produto real.

## Fontes oficiais e limites da pesquisa

- [Motion Tracking — introdução](https://docs.blender.org/manual/en/latest/movie_clip/tracking/introduction.html): tracking 2D/3D, câmera/objeto, plane track, máscaras, calibração e estabilização.
- [Compositing — introdução](https://docs.blender.org/manual/en/latest/compositing/introduction.html): integração de imagens e filmes, cor, camadas, transparência e saídas.
- [Physics — catálogo](https://docs.blender.org/manual/en/latest/physics/index.html): corpos rígidos, tecido, corpos flexíveis, fluidos, partículas, pintura dinâmica, forças e simulações.
- [Denoise Node](https://docs.blender.org/manual/en/latest/compositing/types/filter/denoise.html): uso de aprendizado de máquina e passes auxiliares.
- [Manual Blender](https://docs.blender.org/manual/en/latest/index.html): referência para modelagem, animação, render e automação.

As páginas de tracking, composição, física e denoise foram abertas no navegador após falha no leitor de pesquisa. A matriz reúne técnicas nativas e aplicações propostas; não é uma revisão de todos os add-ons e integrações existentes. Reconstrução por NeRF/Gaussian Splatting, mocap por IA e geração de malhas/texturas são linhas adicionais a investigar com suas ferramentas específicas antes de oferecer como domínio pessoal.
