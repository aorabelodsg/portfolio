---
# Card na home
title: "Stilingue | Chat SAC"
summary: "Redesenho do Chat SAC, o módulo de atendimento da plataforma de IA da Stilingue, junto com a criação do primeiro Design System da empresa: menos cliques para o operador, filas organizadas e uma interface consistente."
ogDescription: "Chat SAC redesenhado sobre o primeiro Design System da Stilingue, com 30+ componentes no produto, −15% de chamados e NPS de 6 para 8 na área de atendimento."
cover: "./images/cover.png"
coverDevice: "./images/cover-device.png"
coverAlt: "Chat SAC da Stilingue exibido em um MacBook"
order: 3

# Página do case — estrutura: visão geral → problema e objetivos → papel → processo (Double Diamond)
# → antes x depois → soluções → impacto → aprendizados
company: "Stilingue Inteligência Artificial"
period: "2020"
hero:
  title: "Chat SAC: atendimento sem atrito"
  subtitle: "Redesenho de ponta a ponta do módulo de atendimento da Stilingue, construído sobre o primeiro Design System da empresa, para que operadores de SAC respondam mais rápido e com menos esforço."
  image: "./images/after-feed.png"

reach:
  title: "Visão geral"
  description: "A Stilingue é uma plataforma SaaS de IA para análise de redes sociais. O Chat SAC é o módulo em que as equipes de atendimento dos clientes respondem comentários, menções e mensagens de Facebook, Instagram e Twitter. Redesenhei o módulo do discovery ao handoff, em paralelo à criação do Design System que passou a sustentar a interface."
  stats:
    - value: "20"
      label: "Telas redesenhadas"
      description: "Feed de conversas em light e dark mode, edição múltipla, filas, roteamentos, calendários e configurações gerais."
    - value: "6"
      label: "Operadores em testes"
      description: "Testes de interface com operadores de SAC e alinhamentos constantes com o gestor da área ao longo do projeto."
    - value: "30+"
      label: "Componentes do Design System"
      description: "Implementados no produto; o Chat SAC foi o primeiro módulo totalmente refeito com os padrões do DS."

challenge:
  eyebrow: "Problema e objetivos"
  title: "Muita informação, pouca hierarquia"
  paragraphs:
    - "O Chat SAC funcionava, mas cobrava caro do operador. Cada mensagem trazia mais de dez ícones do mesmo peso, o status e a criticidade só eram identificados por cor, o filtro reunia mais de vinte campos num único modal e não havia como agir sobre várias conversas ao mesmo tempo. Em dia de pico, o operador gastava tempo organizando a fila em vez de responder o cliente."
    - "Os chamados de suporte e o feedback de Customer Success repetiam o mesmo padrão: dúvidas sobre como filtrar, conversas que se perdiam entre status e retrabalho para classificar uma a uma. Ao mesmo tempo, cada tela tinha seu próprio botão, tipografia e ícone: não havia Design System."
    - "Objetivos de design: (1) reduzir o esforço por conversa; (2) deixar status, criticidade e responsável visíveis sem depender só de cor; (3) permitir organizar o trabalho em filas e regras, não em filtros refeitos a cada turno; (4) reconstruir o módulo sobre um Design System que padronizasse a plataforma."

role:
  eyebrow: "Meu papel"
  title: "Product Designer de ponta a ponta"
  paragraphs:
    - "Fui o designer responsável pelo design de ponta a ponta na squad de atendimento, trabalhando junto ao PM no discovery e na análise de requisitos, e com Engenharia na implementação. Em paralelo, conduzi a criação do primeiro Design System da Stilingue, do business case à documentação."
  cards:
    - icon: "focus-target"
      title: "Discovery com o PM"
      description: "Análise dos chamados do Helpdesk e do feedback de Customer Success, levantamento de requisitos e priorização das dores por impacto no operador."
    - icon: "puzzle-piece"
      title: "UX/UI do módulo"
      description: "Arquitetura de informação, fluxos, wireframes e protótipos em alta fidelidade do feed, da edição múltipla e das configurações."
    - icon: "cog"
      title: "Design System"
      description: "Business case para aprovação do projeto e da adoção do Figma; fundamentos, Design Tokens, componentes, padrões e documentação."
    - icon: "link"
      title: "Testes e handoff"
      description: "Testes de interface com 6 operadores de SAC, alinhamentos com o gestor da área e especificação para Engenharia."

process:
  eyebrow: "Processo"
  title: "Double Diamond, do chamado de suporte à tela"
  intro: "O ponto de partida não foi uma tela, foi o Helpdesk. Usamos o Double Diamond para separar o entendimento do problema da construção da solução, sempre com o operador de SAC no centro."
  phases:
    - diamond: "Problema"
      name: "Descobrir"
      mode: "diverge"
      summary: "Entender onde o operador perdia tempo e por quê."
      activities:
        - "Análise dos chamados do Helpdesk sobre o módulo"
        - "Leitura do feedback de Customer Success"
        - "Mapeamento da jornada do operador num turno de atendimento"
        - "Auditoria da interface atual: ações, estados e inconsistências"
      deliverable: "Mapa de dores agrupadas por frequência e impacto"
    - diamond: "Problema"
      name: "Definir"
      mode: "converge"
      summary: "Transformar dores em requisitos e prioridades com o PM."
      activities:
        - "Análise de requisitos com o PM"
        - "Priorização: feed, ações em massa, filas e regras"
        - "Definição dos estados de status e criticidade"
        - "Alinhamento com o gestor da área de SAC"
      deliverable: "Requisitos priorizados e critérios de sucesso"
    - diamond: "Solução"
      name: "Desenvolver"
      mode: "diverge"
      summary: "Explorar soluções e validar com quem usa o produto todo dia."
      activities:
        - "Wireframes e protótipos do feed e da edição múltipla"
        - "Componentes do Design System criados junto com as telas"
        - "Testes de interface com 6 operadores de SAC"
        - "Iterações a partir dos testes e dos alinhamentos com o gestor"
      deliverable: "Protótipo validado em alta fidelidade"
    - diamond: "Solução"
      name: "Entregar"
      mode: "converge"
      summary: "Levar para produção sem perder o que foi validado."
      activities:
        - "Especificação e handoff para Engenharia"
        - "Componentes do DS implementados e reaproveitados"
        - "Acompanhamento da implementação e ajustes"
        - "Documentação de padrões para os próximos módulos"
      deliverable: "Chat SAC refeito com os padrões do Design System"

comparison:
  eyebrow: "Antes e depois"
  title: "O que havia de ruim e o que melhoramos"
  intro: "Além do visual, o redesenho atacou padronização e facilidade de uso. A tabela resume a análise da interface anterior e a resposta de cada problema no novo Chat SAC."
  before: "./images/before-feed.png"
  beforeLabel: "Chat SAC em 2020: duas barras escuras, painel do autor fixo e ações sem hierarquia (dados de terceiros ocultados)"
  after: "./images/after-feed.png"
  afterLabel: "Novo Chat SAC: lista com status e criticidade, mensagens com ações agrupadas e painel lateral recolhível"
  items:
    - area: "Ações na mensagem"
      before: "Mais de dez ícones cinza do mesmo tamanho e peso em cada mensagem (sentimento, curtir, ocultar, atribuir, checar, responder, Messenger, ticket e excluir), sem rótulo nem prioridade."
      after: "Ações agrupadas por intenção: sentimento num grupo, checar e curtir em destaque, ações secundárias à direita e editar/excluir fora do card, longe do clique acidental."
    - area: "Status e criticidade"
      before: "Status representado por ícones de ticket em seis cores, sem texto; criticidade num menu em que só a cor diferenciava Baixa, Média e Alta."
      after: "Status como ponto colorido e criticidade com ícone, cor e rótulo, visíveis na lista e no cabeçalho da conversa, legíveis também por quem não distingue cores."
    - area: "Lista de conversas"
      before: "Avatar e ícone da rede separados, link da publicação sublinhado em fonte minúscula e nenhuma forma de selecionar conversas."
      after: "Rede social como selo no avatar, publicação como link legível e o avatar vira checkbox para seleção, a base para as ações em massa."
    - area: "Ações em massa"
      before: "Inexistentes: classificar, mudar status ou trocar o respondente era feito conversa por conversa."
      after: "Edição múltipla: o operador seleciona várias conversas e aplica criticidade, status e respondente de uma vez."
    - area: "Organização do trabalho"
      before: "Um modal de filtros com mais de 20 campos em quatro colunas; filtros salvos com nomes como \"03\" e \"123\" e botões coloridos sem padrão."
      after: "Filas personalizadas e roteamentos configurados uma vez, com permissão de visualização por usuário; os filtros pontuais ficaram num painel próprio."
    - area: "Espaço de trabalho"
      before: "Duas barras escuras no topo e um painel do autor sempre aberto ocupando um quarto da tela, com campos de CRM quase vazios."
      after: "Um único cabeçalho, navegação lateral e painel do autor recolhível: a conversa ganhou a maior parte da tela."
    - area: "Padronização visual"
      before: "Tipografias misturadas (inclusive serifada no card da publicação), botões e ícones de famílias diferentes, contraste baixo nas abas do editor."
      after: "Open Sans, ícones de uma única família, campos, chips e botões do Design System e dark mode com os mesmos componentes."

decisions:
  eyebrow: "Soluções"
  title: "Decisões que mudaram o dia do operador"
  intro: "Cada decisão partiu de uma dor recorrente nos chamados ou nos testes com os operadores, e cada componente novo entrou no Design System para ser reaproveitado no restante da plataforma."
  items:
    - title: "Edição múltipla de conversas"
      description: "Selecionar várias conversas pelo avatar e aplicar criticidade, status e respondente numa única ação. A tarefa que mais gerava retrabalho passou a levar alguns cliques."
      image: "./images/bulk-edit.png"
      imageLabel: "Edição múltipla de conversas, com duas conversas selecionadas"
    - title: "Status e criticidade sempre à vista"
      description: "Ponto de status e ícone de criticidade em cada item da lista e no cabeçalho da conversa. O operador prioriza a fila sem abrir conversa por conversa."
      image: "./images/status.png"
      imageLabel: "Lista de conversas com status e criticidade atualizados"
    - title: "Filas e roteamentos no lugar do filtro refeito"
      description: "O que antes era um filtro montado a cada turno virou configuração: filas personalizadas por página, interação, criticidade, status e sentimento, e regras de roteamento com tempo acordado de resposta."
      image: "./images/filas.png"
      imageLabel: "Configuração de filas personalizadas"
    - title: "Regras gerais e acordo de nível de serviço"
      description: "Calendário padrão, tempo acordado de resposta (ANS), anotações automáticas e agrupamento de comentários do Instagram reunidos numa tela de configurações clara, no mesmo padrão de listas e formulários."
      image: "./images/settings.png"
      imageLabel: "Configurações gerais do Chat SAC"
    - title: "Um Design System por baixo de tudo"
      description: "Campos, chips, botões, itens de lista e menus saíram do mesmo Design System, com tokens que permitiram o dark mode sem desenhar outra interface. O Chat SAC foi o primeiro módulo totalmente refeito com esses padrões."
      image: "./images/feed-dark.png"
      imageLabel: "Chat SAC em dark mode com componentes do Design System"

impact:
  eyebrow: "Impacto"
  title: "Melhor para o operador, melhor para o cliente final"
  intro: "O Chat SAC atua diretamente no trabalho do operador. A satisfação do cliente é um efeito indireto: quanto menos tempo o operador perde organizando a fila, mais rápido ele responde."
  direct:
    - title: "Trabalho mais organizado"
      description: "Filas, roteamentos e status visíveis substituíram o filtro refeito a cada turno. Cada operador abre o módulo já com a sua fila."
    - title: "Menos tempo perdido"
      description: "Ações em massa e ações agrupadas por intenção eliminaram etapas repetitivas entre receber a conversa e responder o cliente."
    - title: "Base para escalar"
      description: "Os componentes criados para o Chat SAC entraram no Design System e passaram a ser reaproveitados no restante da plataforma."
  indicatorsTitle: "Indicadores da área de atendimento"
  stats:
    - value: "−15%"
      label: "Chamados de suporte"
      description: "Redução dos chamados abertos no Helpdesk no período, resultado do conjunto de entregas da squad de atendimento."
    - value: "6 → 8"
      label: "NPS"
      description: "Evolução do NPS no mesmo período, para a qual a experiência do operador no Chat SAC contribuiu de forma indireta."
    - value: "30+"
      label: "Componentes do DS"
      description: "Implementados no produto a partir do Design System criado em paralelo ao redesenho."
  note: "Os indicadores de chamados e NPS são da área de atendimento como um todo; o Chat SAC foi uma das entregas que contribuíram para eles."

learnings:
  eyebrow: "Aprendizados"
  title: "O que levo deste projeto"
  items:
    - title: "O Helpdesk é uma fonte de pesquisa"
      description: "Os chamados de suporte apontaram as dores mais caras antes de qualquer entrevista. Analisar com o PM o que se repetia deu foco ao discovery."
    - title: "Teste com quem usa todo dia"
      description: "Seis operadores e um gestor presente valeram mais que muitas opiniões internas: os testes mostraram onde o fluxo travava no ritmo real de atendimento."
    - title: "Design System nasce de um problema real"
      description: "Construir o DS junto com um módulo crítico, e não numa biblioteca isolada, garantiu que cada componente resolvesse uma necessidade concreta e já nascesse implementado."
---

<!--
Notas de produção (não aparecem no site):
- Imagens exportadas do Figma MMZir0BtBlOj0pbWWAV6Sz, página Prototype: after-feed (Feed #1 2:6545), feed-dark (2:3113),
  bulk-edit (Feed #8 2:4555), status (Feed #12 2:3388), filas (2:2551), settings (Gerais 1440 2:2892).
- "Antes": prints de 2020 em D:\docs\DESIGN\__Stilingue\Conversas (before-feed com perfis de terceiros pixelados).
- Conteúdo fictício no Figma: loja de calçados ("Coleção Outono", pedido #48213), nomes brasileiros.
- [CONFIRMAR] período exato do projeto dentro de jun/2019 – nov/2021 (prints antigos de ago/2020, layouts com datas de 2021).
-->
