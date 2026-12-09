---
# Card na home
title: "AdGain"
summary: "Marketplace de imóveis rurais em que a confiança vira produto: validação fundiária em bases oficiais e uma economia de créditos que recompensa quem compartilha informação verificada."
ogDescription: "Marketplace de imóveis rurais já no ar na web e na Google Play, com validação fundiária no mapa: de 12 campos digitados para uma área desenhada."
cover: "./images/cover.png"
coverDevice: "./images/cover-device.png"
coverAlt: "Plataforma AdGain exibida em um iMac e em um iPhone"
order: 2

# Página do case — estrutura em 5 partes: 01 contexto e problema → 02 descoberta e pesquisa →
# 03 exploração e ideação → 04 solução e execução → 05 testes, impacto e aprendizados
sections: ["reach", "challenge", "role", "discovery", "exploration", "decisions", "styleguide", "mcp", "comparison", "impact", "learnings"]
company: "AdGain"
period: "2026"
hero:
  title: "AdGain: conecta valor ao campo"
  image: "./images/hero.png"
  subtitle: "Design de ponta a ponta, do discovery à entrega, de um marketplace web e mobile que conecta compradores e vendedores de terras com transparência e recompensa quem compartilha informação confiável."

reach:
  title: "Visão geral"
  description: "Projeto freelance em dupla com um desenvolvedor, conduzido em Double Diamond e entregue em quatro ciclos validados pelo cliente. O desafio era transformar algo abstrato, a confiança, em fluxo, regra de negócio e receita."
  stats:
    - value: "60+"
      label: "Telas web e mobile"
      description: "Da home pública ao painel administrativo: cadastro, criação de anúncio em 8 etapas, conta, chat, notificações, planos e créditos."
    - value: "3"
      label: "Perfis de usuário"
      description: "Comprador, vendedor (proprietário ou intermediário) e administrador. Uma mesma pessoa pode assumir mais de um papel."
    - value: "5"
      label: "Bases oficiais cruzadas"
      description: "CAR, SIGEF, SNCI, ANM e MapBiomas na análise fundiária que valida a titularidade a partir do polígono desenhado no mapa."
    - value: "9"
      label: "Desbloqueios por créditos"
      description: "Localização, detalhes, solo, infraestrutura, documentação, chat, WhatsApp, acesso completo e destaque de anúncio."

challenge:
  eyebrow: "01 · Contexto e problema"
  title: "Quem é, de fato, o dono da terra?"
  paragraphs:
    - "A AdGain é um marketplace web e mobile de imóveis rurais. O cliente chegou com um material de apresentação e uma versão inicial do sistema, e o objetivo era desenhar o produto de ponta a ponta em torno de uma tese: quem tem informação mais confiável ganha mais."
    - "O mercado de imóveis rurais sofre com assimetria de informação. Anúncios sem verificação, intermediários desconhecidos e dados incompletos deixam o comprador inseguro e abrem espaço para negócios que não avançam ou até para fraudes. Na versão inicial, a validação que deveria diferenciar o produto não aparecia na interface, e o cadastro não orientava quem anunciava."
    - "Objetivos de design: (1) tornar a validação fundiária simples para quem anuncia; (2) deixar claro para quem compra o que está verificado e o que custa desbloquear; (3) mostrar ao vendedor por que vale a pena validar; (4) entregar uma base consistente que o desenvolvimento pudesse implementar sem tradução."

role:
  eyebrow: "Meu papel"
  title: "Product Designer de ponta a ponta"
  paragraphs:
    - "Fui o designer responsável pelo produto, do discovery ao QA visual. Cuidei de identidade visual, arquitetura de informação, fluxos, UI, prototipação e acompanhamento da implementação."
    - "Equipe: eu no design, um desenvolvedor parceiro na implementação e o cliente, que validava cada entrega. Ferramentas: Figma, Claude com MCP do Figma para prototipação, NotebookLM para síntese do modelo de negócio e ambiente de homologação para revisão de design."
  cards:
    - icon: "focus-target"
      title: "Discovery e requisitos"
      description: "Benchmarking, análise do produto existente, levantamento de requisitos com o cliente e priorização do escopo em quatro entregas."
    - icon: "puzzle-piece"
      title: "Marca e fundamentos"
      description: "Logo, paleta, tipografia, iconografia, grid e navegação aplicados como tema sobre Material Design."
    - icon: "cog"
      title: "Prototipação e testes"
      description: "Protótipos com Figma e MCP, testados com o stakeholder antes de ir para o desenvolvimento."
    - icon: "link"
      title: "Handoff contínuo"
      description: "Alinhamento em baixa fidelidade, especificação de estados e revisão de design em homologação."

discovery:
  eyebrow: "02 · Descoberta e pesquisa"
  title: "Entender o negócio antes de desenhar a primeira tela"
  intro: "No primeiro diamante, a pergunta era o que o AdGain precisava provar e o que já existia. Quatro fontes guiaram essa etapa."
  methods:
    - icon: "focus-target"
      title: "Imersão no modelo de negócio"
      description: "Os materiais do cliente viraram um vídeo explicativo no NotebookLM: validação fundiária, níveis de confiança e economia de créditos numa explicação única para cliente, design e dev."
    - icon: "puzzle-piece"
      title: "Análise do produto existente"
      description: "Revisão heurística da versão inicial e do material de apresentação em 7 frentes, do cadastro à LGPD, com problemas e sugestões para cada uma."
    - icon: "link"
      title: "Benchmarking"
      description: "Classificados rurais e portais imobiliários, como Imovelweb e OLX Rural: busca, filtros, mapa, contato e monetização."
    - icon: "cog"
      title: "Requisitos com o cliente"
      description: "Sessões de levantamento de requisitos e uma conversa técnica com o dev sobre stack, integrações e limites."
  image: "./images/descoberta-pt.png"
  imageLabel: "Benchmarking de classificados rurais e as 7 frentes da análise do produto existente"
  insightsTitle: "O que a análise mostrou"
  insights:
    - title: "O diferencial não aparecia"
      finding: "O material prometia uma experiência digital com mapa, dados técnicos e validação, mas a interface não mostrava nada disso."
      response: "A validação no mapa e os selos de confiança viraram o centro do produto."
    - title: "O pequeno proprietário ficava de fora"
      finding: "Textos e design falavam com grandes fazendeiros; quem tem sítio ou chácara podia não se ver ali."
      response: "Filtros por tipo de propriedade (fazenda, sítio, chácara, rancho, haras) e uma linguagem mais simples."
    - title: "O cadastro não orientava"
      finding: "Campos obrigatórios sem sinalização, sem dicas de preenchimento e sem retorno de erro."
      response: "Campos obrigatórios marcados e dicas de preenchimento em cada etapa do cadastro."
    - title: "Cada anúncio era de um jeito"
      finding: "Sem um modelo de apresentação, fotos e informações variavam de anúncio para anúncio."
      response: "Um cadastro de anúncio em 8 etapas, da identificação aos contatos, que padroniza o que o comprador vê."
    - title: "A confiança precisava ser visível"
      finding: "Verificação de identidade e proteção de dados (LGPD) eram citadas, mas não apareciam no fluxo."
      response: "Níveis de validação em selos e contato do anunciante protegido até o desbloqueio."

exploration:
  eyebrow: "03 · Exploração e ideação"
  title: "Testar caminhos antes do acabamento"
  intro: "Com os requisitos priorizados em quatro entregas, explorei fluxos e layouts com o cliente e o dev antes da UI final. Algumas ideias foram descartadas, e o motivo de cada descarte ajudou a definir o produto."
  items:
    - title: "Busca: lista e mapa lado a lado"
      description: "Uma das opções exploradas colocava a lista de imóveis e o mapa lado a lado, com os filtros num painel sobreposto (à esquerda). Na versão final (à direita), o mapa virou uma visão alternativa aos cards, para que mapa e cards tivessem mais espaço, e os filtros ficaram fixos na lateral: são informação essencial para a busca nessa tela e não deviam ficar escondidos num painel."
      image: "./images/busca-opcoes.png"
      imageLabel: "Opção com lista, mapa e filtros sobrepostos, ao lado da versão final com filtros na lateral"
    - title: "Unidades do campo na intenção de compra"
      description: "Na especificação da intenção de compra, cada lista de opções aparece ligada ao seu campo. O detalhamento trouxe unidades que um portal imobiliário comum não teria: área em alqueire paulista, mineiro ou baiano e preço em reais, arroba de boi ou sacas de soja."
      image: "./images/intencao-compra.png"
      imageLabel: "Especificação da intenção de compra, com as unidades de área e de preço"
    - title: "Notificações organizadas por assunto"
      description: "Antes de desenhar a central de notificações, listei os eventos do produto em cinco grupos: anúncios, contatos e negociações, financeiro e assinatura, plataforma, e segurança e conta. A lista virou a base das telas de notificação."
      image: "./images/notificacoes-pt.png"
      imageLabel: "Os eventos do produto organizados em cinco grupos de notificação"
  discardedTitle: "Ideias descartadas"
  discarded:
    - idea: "Busca com lista e mapa lado a lado"
      why: "Dividir a tela apertava o mapa e os cards, e os filtros ficavam escondidos num painel sobreposto, sendo essenciais para a busca."
      instead: "Cards em grade com o mapa como visão alternativa e filtros fixos na lateral."
    - idea: "Localização digitada em 12 campos"
      why: "Muitas propriedades rurais não têm endereço preciso, e coordenadas ou GeoJSON não são dados que o produtor tem à mão."
      instead: "Área desenhada ou importada no mapa (veja o antes e depois, mais abaixo)."
    - idea: "Fluxo de pagamento desenhado do zero"
      why: "O pagamento ficaria com um provedor externo, que já entrega esse fluxo pronto."
      instead: "Checkout do provedor, com o design concentrado em planos e créditos."
    - idea: "Azul como cor de destaque"
      why: "O azul do protótipo inicial não fazia parte da marca."
      instead: "Ocre da paleta da marca, com uma variação mais escura para textos."

decisions:
  eyebrow: "04 · Solução e execução"
  title: "Confiança como interface"
  intro: "A frase que guiou o projeto foi: quem tem informação mais confiável ganha mais. Estas são as decisões que levaram essa ideia para as telas em alta fidelidade."
  items:
    - title: "Ranking de confiança visível"
      description: "Proprietário validado, corretor validado e não validado viram selos nos cards, no detalhe do anúncio e no perfil do vendedor. O nível afeta a visibilidade e quanto o anunciante recebe a cada desbloqueio."
      image: "./images/selos.png"
      imageLabel: "Selos de validação na busca"
    - title: "Informação desbloqueada por créditos"
      description: "O detalhe do anúncio mostra o essencial e protege o que tem valor: localização, detalhes técnicos e infraestrutura aparecem desfocados, cada um com seu custo. Um pacote de acesso completo dá desconto, e o saldo fica sempre à vista."
      image: "./images/detalhe-creditos.png"
      imageLabel: "Detalhe do anúncio com desbloqueios"
    - title: "Economia circular em três abas"
      description: "Planos de assinatura, compra de créditos avulsos e Meus ganhos convivem na mesma tela. Quem vende vê o saldo sacável, as regras de saque e o histórico de recompensas. Assim, o incentivo para validar o anúncio fica explícito."
      image: "./images/meus-ganhos.png"
      imageLabel: "Planos e Créditos"
    - title: "Consistência antes de escalar"
      description: "Uma auditoria do protótipo unificou logo, cores (o azul fora da marca deu lugar ao ocre #D3983C), superfícies, tags, nomes de planos e textos, e criou tokens e componentes próprios para créditos e validação."
      image: "./images/equalizacao.png"
      imageLabel: "Antes e depois da equalização"

styleguide:
  eyebrow: "Guia de estilo"
  title: "Cores do campo sobre o Material Design"
  intro: "A identidade foi aplicada como tema sobre o Material Design, que o desenvolvimento já usava (Angular Material). A marca chegou ao código sem componentes feitos do zero, e o esforço de design ficou no que era próprio do AdGain."
  image: "./images/guia-de-estilo-pt.png"
  imageLabel: "Logo nas versões principal e negativa, paleta da marca, tokens de interface e tipografia Roboto"
  rationale:
    - title: "Paleta tirada da terra"
      description: "Verdes, ocre, areia e terracota saem do logo e situam o produto no campo, para um público que vai do pequeno produtor ao investidor."
    - title: "Contraste antes da cor"
      description: "O ocre da marca tem contraste de 2,5:1 sobre branco, abaixo do mínimo para texto. Preços, localização e links em ocre usam uma variação mais escura, com 5,6:1 (AA)."
    - title: "Validação que não depende de cor"
      description: "Os selos combinam ícone, cor e texto (Proprietário validado, Corretor validado) e continuam legíveis para quem não distingue cores."
    - title: "Material como base"
      description: "Com um designer e um dev, partir dos componentes do Material deixou tempo para os fluxos críticos: validação e créditos."

mcp:
  eyebrow: "Execução com IA e handoff"
  title: "Prototipação com MCP e Figma, perto do desenvolvimento"
  intro: "Com um designer e um desenvolvedor, a velocidade de decisão definia o prazo. A IA generativa entrou em pontos específicos do processo, sempre com revisão humana antes de chegar ao cliente ou ao código. Já o handoff deixou de ser um evento e virou uma conversa contínua."
  cards:
    - icon: "focus-target"
      title: "Alinhamento de negócio"
      description: "Materiais do cliente sintetizados em vídeo com NotebookLM: uma explicação única da validação e da economia de créditos para cliente, design e dev."
    - icon: "puzzle-piece"
      title: "Prototipação com MCP"
      description: "Claude conectado ao Figma via MCP para gerar variações de fluxo e telas a partir de descrições e dos componentes do arquivo."
    - icon: "link"
      title: "Handoff constante"
      description: "Baixa fidelidade combinada com o dev antes da UI final, estados especificados no Figma e revisão de cada tela em homologação."
  role: "Defini onde a IA entraria no fluxo e revisei cada saída: a IA gerava alternativas, telas iniciais e inventários de consistência; as decisões de produto, a hierarquia e os padrões continuaram sendo de design. Com o dev, mantive um ciclo curto de alinhar, implementar e revisar na tela real."
  impacts:
    - "Menos tempo entre ideia e tela validável com o stakeholder"
    - "Cliente, design e dev partindo da mesma explicação do negócio"
    - "Quase nenhum ajuste depois da implementação"
    - "Mais tempo para os fluxos críticos: validação e créditos"

comparison:
  eyebrow: "05 · Testes, impacto e aprendizados"
  title: "Antes e depois: a localização do imóvel"
  intro: "Cada ciclo terminava com o cliente navegando nos protótipos e revisando as telas em homologação. A localização do imóvel mostra bem o que essas rodadas mudaram: a primeira versão pedia doze campos digitados; a versão validada pede uma área no mapa."
  before: "./images/localizacao-antes.png"
  beforeLabel: "Primeira versão: CEP, endereço, latitude, longitude, código IBGE e polígono em GeoJSON, digitados à mão"
  after: "./images/localizacao-depois.png"
  afterLabel: "Versão validada: área desenhada ou importada no mapa, com a análise fundiária na mesma tela"
  items:
    - area: "Localização"
      before: "12 campos, 6 obrigatórios, incluindo latitude e longitude em formato decimal."
      after: "Busca por município ou coordenadas, minha localização, importação de KML ou polígono desenhado no mapa."
    - area: "Área do imóvel"
      before: "Digitada à mão na etapa anterior, em metros quadrados."
      after: "Calculada a partir do polígono desenhado (ex.: 135,2 ha)."
    - area: "Validação"
      before: "Nenhum retorno na tela sobre os dados informados."
      after: "Análise fundiária na hora: SIGEF/INCRA, titularidade, CAR, SNCI e ANM, cada um com seu resultado."
    - area: "Sem correspondência"
      before: "Nenhum caminho previsto na etapa."
      after: "Envio de documentos para validação manual."

impact:
  eyebrow: "Resultados"
  title: "O que o projeto entregou"
  intro: "As quatro entregas foram aprovadas pelo cliente, e o AdGain já está no ar, na web e na loja do Android (Google Play)."
  direct:
    - title: "Validação no centro do fluxo"
      description: "A área desenhada no mapa já sai cruzada com as bases oficiais, sem pedir dados técnicos a quem anuncia."
    - title: "Confiança visível em todo o produto"
      description: "Selos de validação na busca, no anúncio e no perfil do vendedor, e informação protegida até o desbloqueio."
    - title: "Design que chegou inteiro ao código"
      description: "Handoff contínuo e revisão em homologação: quase nenhum ajuste depois da implementação."
  indicatorsTitle: "Números do projeto"
  stats:
    - value: "4"
      label: "Entregas validadas"
      description: "Fundamentos e setup; busca e chat; proprietário e comprador; ADM e QA. Cada uma aprovada pelo cliente."
    - value: "12 → 1"
      label: "Campos para localizar o imóvel"
      description: "Doze campos digitados deram lugar a uma área marcada no mapa."
    - value: "≈0"
      label: "Ajustes pós-implementação"
      description: "Handoff contínuo e revisão na tela real fizeram com que quase nada voltasse para retrabalho depois de implementado."
  note: "O AdGain foi lançado recentemente e ainda não há métricas de uso: os números acima são de entrega."

learnings:
  eyebrow: "Aprendizados"
  title: "O que levo deste projeto"
  items:
    - title: "Regra de negócio é material de design"
      description: "Créditos, níveis de validação e repasses só fazem sentido para o usuário quando aparecem no momento da decisão."
    - title: "Testar com quem decide, cedo"
      description: "Sessões com o stakeholder sobre protótipos evitaram que discussões de escopo chegassem ao código."
    - title: "Consistência é uma etapa, não um acaso"
      description: "Uma rodada explícita de equalização com tokens e componentes evitou que o produto crescesse em várias direções."
  next:
    title: "Próximos passos"
    items:
      - "Medir em produção a taxa de anúncios validados e de desbloqueios, para saber se a confiança visível muda o comportamento de compra."
      - "Testar o cadastro com produtores e corretores, além do cliente, começando pela validação no mapa."
      - "Revisar a economia de créditos com dados reais: preço de cada desbloqueio e repasse por nível de validação."
---

<!--
  Notas de produção (não são renderizadas no site).

  Confirmado pelo Allan (29/11/2026): motivo da busca, justificativa da paleta, produto no ar (web e Google Play), sem métricas ainda.
  Logo do concorrente borrado no print do benchmark (descoberta-pt/en).

  [CONFIRMAR]
  - Próximos passos: são os seus?
  - "≈0 ajustes pós-implementação" vem do currículo (experiência freelancer); manter só se valer para o AdGain.
  - Os valores de "Meus ganhos" e "Planos" no Figma são ilustrativos.

  Mídia (Figma plataforma-adgain nCNwktXZ3OXohw7rFgLb1m):
  | Imagem               | Origem                                                                     |
  |----------------------|----------------------------------------------------------------------------|
  | descoberta-pt/en     | layouts › Section 1: captura do benchmark (0:15168) + notas da análise     |
  | busca-opcoes         | layouts › Section 2 "Opção 2" (0:15178) x layouts – equalizado › Home Logado (6:7787) |
  | intencao-compra      | layouts › INTENÇÃO DE COMPRA (0:16319), recorte                             |
  | notificacoes-pt/en   | layouts › Section 1: notas de notificações (0:15170 a 0:15174)              |
  | guia-de-estilo-pt/en | branding (logo 1:5455, paleta 1:5431) + variáveis "AdGain / Brand"          |
  | localizacao-antes    | layouts › Criação de Anúncio #3 (0:13504)                                   |
  | localizacao-depois   | layouts – equalizado › Criação de Anúncio – Localização e validação (10:10670) |
-->
