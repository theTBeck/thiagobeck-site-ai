# Thiago Beck — portfólio pessoal

Versão pessoal da landing page, assinada **Thiago Beck**. HTML, React e CSS compõem a interface; Python valida o catálogo e gera os currículos em texto. Idiomas: português, inglês e italiano.

Esta branch **não** deve ser mesclada em `main` nem publicada no GitHub Pages. A versão de empresa permanece intacta em `main` (STUDIO PHOTON).

## Marca (DoiDONNA)

Assinatura oficial em `public/brand/`. O hero continua em CSS (Bebas Neue / Manrope, mesma receita do STUDIO PHOTON). Os SVGs são paths de Bebas Neue 400, sem fonte externa.

- `thiago-beck-header-claro.svg` / `thiago-beck-header-escuro.svg` — header (24 px)
- `thiago-beck-wordmark-claro.svg` / `thiago-beck-wordmark-escuro.svg` — lockup THIAGO / BECK
- `thiago-beck-wordmark-linha-claro.svg` / `thiago-beck-wordmark-linha-escuro.svg` — rodapé + filete `#e39a3b`
- `favicon/favicon-tb.svg`, `favicon.ico`, `favicon-tb-16.png`, `favicon-tb-32.png`, `apple-touch-icon-180.png`, `favicon-tb-512.png`
- `og/og-thiago-beck-1200x630.png` — Open Graph 1200×630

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
