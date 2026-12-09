# Imagens do site

- `profile-bw.jpg` — retrato P&B original (1024×1024, fundo quase preto), fornecido pelo Allan, sem edição. Fonte do arquivo abaixo; mantido como original.
- `profile-bw-hd.jpg` — o mesmo retrato ampliado para 2048×2048 (sharp, lanczos3 + nitidez leve, JPEG q94) para telas retina. Usado no hero da home: no desktop sangra à direita com degradê (CSS mask) e `mix-blend-mode: lighten`; no mobile vira um avatar quadrado acima do texto.
- `profile-resume-bw.jpg` — P&B de braços cruzados (928×1152), fornecido pelo Allan, sem edição. Usado no topo do currículo dentro de `src/components/PhotoFrame.astro`.
- `ai/illustration-design-tool.jpg` e `ai/illustration-design-system.jpg` — ilustrações geradas por IA (Figma `generate_image`, nov/2026) para a grade do Resumo do currículo (`src/components/SummaryBento.astro`).

Regra do portfolio: nada arredondado — imagens, blocos e botões com cantos retos.
