# Thiago Beck — portfólio pessoal

Fonte da landing page em português, inglês e italiano. HTML, React e CSS compõem a interface; Python valida o catálogo e gera os currículos em texto.

Esta branch apresenta **Thiago Beck** como profissional individual (Diretor de Fotografia, Diretor de Cena e Produtor Audiovisual com IA). O `main` permanece a versão de empresa/fornecedor (STUDIO PHOTON) e não deve ser alterado até aprovação.

## Publicação

Cada envio para `main` compila a página e publica o diretório `dist` no GitHub Pages. Esta versão pessoal só deve ser publicada depois da revisão e do merge explícitos.

Os textos estão em `src/content.js` e `src/products.js`. Imagens e filmes destacados na página estão em `public/media`; as versões públicas dos vídeos são cópias de distribuição. Os originais de montagem permanecem fora deste repositório. O reel da abertura conserva 1080p, a sequência e a trilha sonora. Os 30 links do acervo apontam diretamente para os repositórios GitHub Pages existentes `DoPSite-films-1` e `DoPSite-films-2`.

Para atualizar: altere os arquivos, execute `pnpm install` e `pnpm run build`, revise as rotas `/pt/`, `/en/` e `/it/`, depois envie a alteração para revisão. A publicação em `main` ocorre automaticamente e não faz parte desta branch.
