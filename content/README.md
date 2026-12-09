# Conteúdo do portfolio

O conteúdo fica separado do código: cada case é uma pasta com um `index.md` e uma pasta `images/`.

```
content/
  cases/
    _template.md              ← modelo para novos cases
    orquestra-btg-pactual/
      index.md                ← frontmatter = conteúdo da página
      images/
```

- Todo o texto da página vive no **frontmatter** do `index.md`. O schema está em `src/content.config.ts`.
- Cada bloco (`reach`, `challenge`, `role`, `decisions`, `engineering`, `results`, `mcp`, `learnings`) é opcional: se não existir, a seção não aparece.
- `draft: true` mostra o case na home como "Em breve" e não gera a página.
- O corpo do markdown (abaixo do `---`) serve para notas de produção e não é renderizado.
- Os blocos espelham os componentes do frame "Cases | Orquestra - BTG Pactual" no Figma: `case/section-heading`, `case/info-card`, `case/stat-card`, `case/decision-row`, `case/chart-card`.
