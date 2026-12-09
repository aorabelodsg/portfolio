// Idiomas do site. PT fica na raiz (/), EN em /en/.
export const languages = { pt: 'Português', en: 'English' } as const;
export type Lang = keyof typeof languages;
export const defaultLang: Lang = 'pt';

export function getLang(url: URL): Lang {
  return url.pathname.startsWith('/en/') || url.pathname === '/en' ? 'en' : 'pt';
}

/** Prefixa um caminho interno com o idioma (ex.: '/#cases' → '/en/#cases'). */
export function localize(path: string, lang: Lang): string {
  if (lang === defaultLang) return path;
  return `/${lang}${path.startsWith('/') ? path : `/${path}`}`;
}

const ui = {
  pt: {
    'meta.description':
      'Allan Rabelo — Senior Product Designer: UX/UI de ponta a ponta, Product Discovery e pesquisa, testes de usabilidade, Design Systems, cultura e maturidade de Design e IA Generativa no processo de design.',
    'nav.label': 'Principal',
    'nav.home': 'Home',
    'nav.about': 'Sobre mim',
    'nav.cases': 'Estudos de caso',
    'nav.contact': 'Contatos',
    'lang.label': 'Idioma',
    'footer.rights': 'Todos os direitos reservados.',
    'btn.back': 'Voltar',
    'btn.details': 'Detalhes',
    'btn.soon': 'Em breve',
    'cta.whatsapp': 'WhatsApp',
    'cta.email': 'E-mail',
    'cta.waText': 'Olá, Allan! Vi seu portfólio e gostaria de conversar.',
    'cta.eyebrow': 'Entre em contato',
    'cta.title': 'Vamos construir produtos juntos?',
    'cta.text': 'Se acredita que meu perfil pode agregar valor ao seu time, estou disponível para novas oportunidades.',
    'case.myRole': 'Meu papel',
    'case.impacts': 'Impactos percebidos',
    'case.diverge': 'Divergir',
    'case.converge': 'Convergir',
    'case.deliverable': 'Entregável',
    'case.before': 'Antes',
    'case.after': 'Depois',
    'case.tableLabel': 'Problemas encontrados e melhorias',
    'case.area': 'Área',
    'case.wasBad': 'O que havia de ruim',
    'case.improved': 'O que melhoramos',
    'chart.baseline': 'base de comparação',
    'chart.changeFrom': 'variação de',
    'chart.to': 'para',
    'chart.platform': 'Plataforma',
    'chart.change': 'Variação',
    'case.insight': 'Insight',
    'case.found': 'O que encontrei',
    'case.response': 'Como o design respondeu',
    'case.idea': 'Ideia',
    'case.whyNot': 'Por que ficou de fora',
    'case.instead': 'O que entrou no lugar',
  },
  en: {
    'meta.description':
      'Allan Rabelo — Senior Product Designer: end-to-end UX/UI, Product Discovery and research, usability testing, Design Systems, Design culture and maturity, and Generative AI in the design workflow.',
    'nav.label': 'Main',
    'nav.home': 'Home',
    'nav.about': 'About',
    'nav.cases': 'Case studies',
    'nav.contact': 'Contact',
    'lang.label': 'Language',
    'footer.rights': 'All rights reserved.',
    'btn.back': 'Back',
    'btn.details': 'Details',
    'btn.soon': 'Coming soon',
    'cta.whatsapp': 'WhatsApp',
    'cta.email': 'Email',
    'cta.waText': "Hi Allan! I saw your portfolio and would like to talk.",
    'cta.eyebrow': 'Get in touch',
    'cta.title': 'Shall we build products together?',
    'cta.text': "If you believe my profile can add value to your team, I'm open to new opportunities.",
    'case.myRole': 'My role',
    'case.impacts': 'Perceived impact',
    'case.diverge': 'Diverge',
    'case.converge': 'Converge',
    'case.deliverable': 'Deliverable',
    'case.before': 'Before',
    'case.after': 'After',
    'case.tableLabel': 'Problems found and improvements',
    'case.area': 'Area',
    'case.wasBad': 'What was wrong',
    'case.improved': 'What we improved',
    'chart.baseline': 'baseline',
    'chart.changeFrom': 'change from',
    'chart.to': 'to',
    'chart.platform': 'Platform',
    'chart.change': 'Change',
    'case.insight': 'Insight',
    'case.found': 'What I found',
    'case.response': 'How the design responded',
    'case.idea': 'Idea',
    'case.whyNot': 'Why it was dropped',
    'case.instead': 'What replaced it',
  },
} as const;

export type UIKey = keyof (typeof ui)['pt'];

export function useTranslations(lang: Lang) {
  return (key: UIKey): string => ui[lang][key] ?? ui[defaultLang][key];
}
