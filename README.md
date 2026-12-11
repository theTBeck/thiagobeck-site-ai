# Thiago Beck — portfólio pessoal

Versão pessoal da landing page, assinada **Thiago Beck**. HTML, React e CSS compõem a interface; Python valida o catálogo e gera os currículos em texto. Idiomas: português, inglês e italiano.

Esta branch **não** deve ser mesclada em `main` nem publicada no GitHub Pages. A versão de empresa permanece intacta em `main` (STUDIO PHOTON).

## Marca (drop-in)

Arquivos em `public/brand/` — a direção de arte (DoiDONNA) pode substituí-los sem alterar código:

- `wordmark-light.svg` / `wordmark-dark.svg` — wordmark Thiago Beck
- `monogram-light.svg` / `monogram-dark.svg` — monograma **TB**
- `favicon.svg` — favicon **TB**
- `og-image.png` — Open Graph 1200×630

## Desenvolvimento

```sh
pnpm install
pnpm prepare:content
pnpm dev
```

Build de produção (sem deploy):

```sh
pnpm build
pnpm preview
```

Rotas: `/pt/`, `/en/`, `/it/` e `/pt/reel/`, `/en/reel/`, `/it/reel/`.

Os textos estão em `src/content.js` e `src/products.js`. Imagens e filmes destacados estão em `public/media`. Os 30 links do acervo apontam para `DoPSite-films-1` e `DoPSite-films-2`.
