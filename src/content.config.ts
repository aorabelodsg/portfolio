import { defineCollection, type SchemaContext } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const icon = z.enum(['puzzle-piece', 'cog', 'link', 'focus-target']);

const card = z.object({
  icon,
  title: z.string(),
  description: z.string(),
});

const stat = z.object({
  value: z.string(),
  label: z.string(),
  description: z.string(),
});

const heading = {
  eyebrow: z.string().optional(),
  title: z.string(),
};

// Cada case tem uma pasta em content/cases/<slug>/: index.md (PT) e en.md (EN, mesma estrutura).
// O EN alimenta a home em inglês e as páginas /en/cases/<slug>/; sem en.md, o case aparece só em PT.
const caseSchema = ({ image }: SchemaContext) =>
    z.object({
      // Card na home
      title: z.string(),
      summary: z.string(),
      // frase da prévia de compartilhamento (og:description), com o resultado principal do case
      ogDescription: z.string().optional(),
      cover: image(),
      coverDevice: image().optional(),
      coverAlt: z.string(),
      order: z.number(),
      draft: z.boolean().default(false),

      // Página do case
      // Ordem das seções (opcional). Sem ela, vale a ordem padrão de CasePage.astro.
      sections: z
        .array(z.enum(['reach', 'challenge', 'role', 'discovery', 'process', 'exploration', 'comparison', 'decisions', 'styleguide', 'impact', 'results', 'mcp', 'learnings']))
        .optional(),
      company: z.string().optional(),
      period: z.string().optional(),
      hero: z
        .object({
          title: z.string(),
          subtitle: z.string(),
          image: image().optional(),
        })
        .optional(),
      reach: z
        .object({ title: z.string(), description: z.string(), stats: z.array(stat) })
        .optional(),
      challenge: z.object({ ...heading, paragraphs: z.array(z.string()) }).optional(),
      role: z
        .object({ ...heading, paragraphs: z.array(z.string()), cards: z.array(card) })
        .optional(),
      // Descoberta e pesquisa: métodos (cards), quadro de evidências e insights (o que encontrei → como respondi)
      discovery: z
        .object({
          ...heading,
          intro: z.string(),
          methods: z.array(card),
          image: image().optional(),
          imageLabel: z.string().optional(),
          insightsTitle: z.string(),
          insights: z.array(z.object({ title: z.string(), finding: z.string(), response: z.string() })),
        })
        .optional(),
      // Exploração e ideação: caminhos explorados (com imagem) + ideias descartadas e o porquê
      exploration: z
        .object({
          ...heading,
          intro: z.string(),
          items: z.array(z.object({ title: z.string(), description: z.string(), image: image().optional(), imageLabel: z.string() })),
          discardedTitle: z.string().optional(),
          discarded: z.array(z.object({ idea: z.string(), why: z.string(), instead: z.string() })).optional(),
        })
        .optional(),
      // Guia de estilo: quadro (logo, cores, tipografia) + justificativas visuais
      styleguide: z
        .object({
          ...heading,
          intro: z.string(),
          image: image(),
          imageLabel: z.string(),
          rationale: z.array(z.object({ title: z.string(), description: z.string() })),
        })
        .optional(),
      // Processo em fases (ex.: Double Diamond): diagrama + atividades e entregáveis por fase
      process: z
        .object({
          ...heading,
          intro: z.string(),
          phases: z.array(
            z.object({
              diamond: z.string(),
              name: z.string(),
              mode: z.enum(['diverge', 'converge']),
              summary: z.string(),
              activities: z.array(z.string()),
              deliverable: z.string(),
            }),
          ),
        })
        .optional(),
      // Antes x depois: prints lado a lado + tabela "o que havia de ruim / o que melhoramos"
      comparison: z
        .object({
          ...heading,
          intro: z.string(),
          before: image(),
          beforeLabel: z.string(),
          after: image(),
          afterLabel: z.string(),
          items: z.array(z.object({ area: z.string(), before: z.string(), after: z.string() })),
        })
        .optional(),
      decisions: z
        .object({
          ...heading,
          intro: z.string(),
          items: z.array(
            z.object({
              title: z.string(),
              description: z.string(),
              image: image().optional(),
              imageLabel: z.string(),
            }),
          ),
        })
        .optional(),
      results: z
        .object({
          ...heading,
          // um parágrafo ou vários
          intro: z.union([z.string(), z.array(z.string())]),
          baseline: z.string(),
          current: z.string(),
          charts: z.array(
            z.object({
              title: z.string(),
              caption: z.string(),
              groups: z.array(
                z.object({ label: z.string(), delta: z.number(), display: z.string() }),
              ),
            }),
          ),
          note: z.string().optional(),
        })
        .optional(),
      // Impacto: efeitos diretos da entrega + indicadores da área (com nota de atribuição)
      impact: z
        .object({
          ...heading,
          intro: z.string(),
          direct: z.array(z.object({ title: z.string(), description: z.string() })),
          indicatorsTitle: z.string(),
          stats: z.array(stat),
          note: z.string().optional(),
        })
        .optional(),
      mcp: z
        .object({
          ...heading,
          intro: z.string(),
          cards: z.array(card),
          role: z.string(),
          impacts: z.array(z.string()),
        })
        .optional(),
      learnings: z
        .object({
          ...heading,
          items: z.array(z.object({ title: z.string(), description: z.string() })),
          // próximos passos (lista curta, abaixo dos aprendizados)
          next: z.object({ title: z.string(), items: z.array(z.string()) }).optional(),
        })
        .optional(),
    });

const cases = defineCollection({
  loader: glob({ pattern: '*/index.md', base: './content/cases' }),
  schema: caseSchema,
});

const casesEn = defineCollection({
  // id = nome da pasta, igual ao do case em PT
  loader: glob({ pattern: '*/en.md', base: './content/cases', generateId: ({ entry }) => entry.split('/')[0] }),
  schema: caseSchema,
});

const job = z.object({
  company: z.string(),
  role: z.string(),
  period: z.string(),
  meta: z.string(),
});

const resume = defineCollection({
  // index.md = PT, en.md = EN
  loader: glob({ pattern: '*.md', base: './content/resume' }),
  schema: z.object({
    name: z.string(),
    headline: z.string(),
    location: z.string(),
    tag: z.string(),
    email: z.string(),
    linkedin: z.string().optional(),
    website: z.string().optional(),
    pdf: z.string().optional(),
    summary: z.object({
      ...heading,
      paragraphs: z.array(z.string()),
      // destaques ao lado do resumo: tempo de carreira, empresas, setores, skills (value opcional)
      facts: z
        .array(z.object({
            value: z.string().optional(),
            label: z.string(),
            text: z.string().optional(),
            icon: z.string().optional(),
            items: z.array(z.string()).optional(),
          }))
        .optional(),
    }),
    experience: z.object({
      ...heading,
      items: z.array(
        job.extend({
          // parágrafo de contexto, sempre visível (como no LinkedIn)
          description: z.string().optional(),
          highlights: z.array(z.string()).default([]),
          // slug de um case em content/cases
          case: z.string().optional(),
        }),
      ),
    }),
    skills: z.object({
      ...heading,
      groups: z.array(z.object({ title: z.string().optional(), items: z.array(z.string()) })),
    }),
    education: z.object({
      ...heading,
      cards: z.array(z.object({ title: z.string(), description: z.string() })),
      certifications: z.array(z.object({ title: z.string(), issuer: z.string(), date: z.string() })),
      // idiomas (seção IDIOMAS do PDF)
      languages: z.array(z.object({ name: z.string(), level: z.string() })).optional(),
    }),
  }),
});

export const collections = { cases, casesEn, resume };
