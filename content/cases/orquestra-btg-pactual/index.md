---
# Card na home
title: "Orquestra | BTG Pactual"
summary: "Evolução do Design System corporativo do BTG Pactual: 80+ componentes acessíveis e uma base única de design e código para 5 produtos B2C e 12+ parceiros White Label."
ogDescription: "Design System do BTG Pactual com 80+ componentes, adotado por 110+ designers: −39% de incidentes de interface e implementação em 2 sprints, não 4."
cover: "./images/cover.png"
coverAlt: "Componentes do Orquestra em Light e Dark Mode"
order: 1

# Página do case — espelha o frame "Cases | Orquestra - BTG Pactual" no Figma
company: "BTG Pactual"
period: "2021 — 2026"
hero:
  title: "Orquestra Design System"
  subtitle: "Escalando a experiência digital do BTG Pactual com uma plataforma unificada de design e desenvolvimento."
  image: "./images/hero.svg"

reach:
  title: "O alcance do Orquestra"
  description: "Mais do que uma biblioteca de componentes, o Orquestra é uma plataforma que conecta equipes, produtos e tecnologias em torno de uma linguagem comum. Sua evolução permitiu escalar experiências digitais com consistência, eficiência e qualidade, apoiando dezenas de designers, produtos e parceiros dentro do ecossistema BTG Pactual."
  stats:
    - value: "80+"
      label: "Componentes"
      description: "Biblioteca robusta composta por componentes escaláveis, acessíveis e preparados para diferentes contextos de uso em web e mobile."
    - value: "110+"
      label: "Designers atendidos"
      description: "Suporte contínuo aos times por meio de documentação, refinamentos, sessões de alinhamento e evolução colaborativa do sistema."
    - value: "5"
      label: "Produtos B2C do BTG"
      description: "Padronização da experiência em produtos voltados ao cliente final, garantindo consistência visual e comportamental em toda a jornada."
    - value: "12+"
      label: "Produtos parceiros"
      description: "Arquitetura adaptável que possibilita a personalização da identidade visual sem comprometer a consistência estrutural do sistema."
    - value: "7"
      label: "Tecnologias suportadas"
      description: "React, Angular, Vue, CSS, Swift, Kotlin e Flutter compartilhando os mesmos princípios, tokens e componentes."
    - value: "2"
      label: "Temas nativos (Light & Dark)"
      description: "Experiência consistente e acessível em diferentes contextos de uso, sem necessidade de manutenção paralela de componentes."

challenge:
  eyebrow: "O desafio"
  title: "Uma base única para um ecossistema em expansão"
  paragraphs:
    - "À medida que o ecossistema digital do BTG Pactual crescia, diferentes produtos e equipes passaram a enfrentar desafios relacionados à consistência das interfaces e à manutenção de padrões compartilhados. Componentes semelhantes eram criados de formas diferentes, aumentando o retrabalho e tornando a evolução dos produtos mais lenta e custosa."
    - "Ao mesmo tempo, a expansão para novos parceiros e iniciativas White Label exigia uma solução capaz de equilibrar padronização e flexibilidade, permitindo adaptar identidades visuais sem comprometer a experiência dos usuários."
    - "O desafio era criar uma base única e escalável que reduzisse inconsistências, acelerasse o desenvolvimento e suportasse o crescimento contínuo do ecossistema digital do BTG Pactual."

role:
  eyebrow: "Meu papel"
  title: "Entre o Figma e o código"
  paragraphs:
    - "Fiz parte de um time de Design System com 4 designers, 1 QA e 5 desenvolvedores."
    - "Meu principal destaque foi atuar lado a lado com a Engenharia: handoffs detalhados para refinar necessidades, definir comportamentos e estados e garantir que o que era especificado no Figma chegasse fiel ao código."
  cards:
    - icon: "link"
      title: "Design ↔ Engenharia"
      description: "Handoffs detalhados, definição de comportamentos e estados e validação com QA em React, Angular, Vue, Swift, Kotlin e Flutter."
    - icon: "focus-target"
      title: "Padrões de interação"
      description: "Arquitetura de interface e padrões usados nos 5 produtos B2C e adaptados para 12+ parceiros White Label."
    - icon: "puzzle-piece"
      title: "Biblioteca de componentes"
      description: "80+ componentes acessíveis (WCAG) com Design Tokens, estados e temas Light e Dark."
    - icon: "cog"
      title: "Governança"
      description: "Documentação, gestão de componentes e acompanhamento de adoção e eficiência de entrega com a Engenharia."

decisions:
  eyebrow: "Decisões-chave"
  title: "Regras sistêmicas no lugar de exceções por marca"
  intro: "Para que White Labels e Dark Mode funcionassem sem alterar componentes, o Orquestra 2.0 foi construído sobre regras que valem para qualquer marca e qualquer modo."
  items:
    - title: "Cores pensadas em camadas"
      description: "Background-base é sempre a primeira camada; neutral-base cria seções; Emphasis, Primary, Status e Support se sobrepõem. Três cenários (básico, intermediário e avançado) documentam como as cores se comportam em cada conjunto de camadas."
      image: "./images/camadas.png"
      imageLabel: "Camadas: básica, intermediária e avançada"
    - title: "Paletas tonais com regra de inversão"
      description: "Cada paleta tem 10 tons. A cor de marca na posição 70 é promovida a primary-base e sua inversa fica na 90; as extremidades ficam reservadas para fundos. A mesma regra espelha a paleta no Dark Mode, e assim qualquer marca entra no sistema mantendo o contraste."
      image: "./images/paletas.png"
      imageLabel: "Construção das cores"
    - title: "Inverse e Hybrid Mode"
      description: "Light e Dark podem coexistir na mesma tela: ao acionar a variante Inverse, o componente assume sua cor oposta, como uma miniatura do modo escuro. Ideal para elementos de alto contraste, como o Floater."
      image: "./images/inverse.png"
      imageLabel: "Inverse e escala invertida"
    - title: "Estados por sobreposição"
      description: "Hover, Pressed e Disabled nascem de uma camada de sobreposição com opacidade sobre a cor base, funcionando igual nos dois modos. O foco via teclado usa tokens dedicados de outline."
      image: "./images/estados.png"
      imageLabel: "Cores de estado"
    - title: "Tipografia com papéis claros"
      description: "Uma escala organizada em roles (heading, body, caption, overline e button), aplicados por token. A comparação entre a tela atual e o Orquestra 2.0 mostra o ganho de hierarquia."
      image: "./images/tipografia.png"
      imageLabel: "Today vs Orquestra 2.0"

results:
  eyebrow: "Resultados"
  title: "Um Orquestra mais estável e mais fácil de usar"
  intro:
    - "Um Design System só gera valor quando o que está no Figma é o que chega ao usuário. Meu foco foi o acompanhamento próximo do desenvolvimento: handoffs para refinar requisitos, definição de comportamentos e estados e validação junto ao QA em cada plataforma."
    - "Comparando 2024 com 2025, os dados de acompanhamento junto à Engenharia mostraram times mais autônomos e entregas com mais qualidade, com 80+ componentes adotados por 110+ designers."
  baseline: "2024"
  current: "2025"
  charts:
    - title: "Atendimentos"
      caption: "Mais maturidade e eficiência: times resolvendo mais sozinhos."
      groups:
        - { label: "Mobile", delta: -35, display: "−35%" }
        - { label: "Web", delta: -39, display: "−39%" }
    - title: "Bugs"
      caption: "Mais qualidade nas entregas."
      groups:
        - { label: "Mobile", delta: -56, display: "−56%" }
        - { label: "Web", delta: -16, display: "−16%" }
  note: "Valores aproximados. 2024 = base de comparação; barras de 2025 proporcionais à variação."

mcp:
  eyebrow: "Evolução com IA"
  title: "MCP: o Design System como assistente"
  intro: "Participei da adoção do Model Context Protocol (MCP) como uma camada inteligente sobre a documentação do Orquestra. Combinado a skills desenvolvidas pelo time, ele permite consultar componentes, padrões, regras de uso, acessibilidade e APIs direto no fluxo de trabalho. O conhecimento deixou de depender só da documentação ou do time de Design System."
  cards:
    - icon: "puzzle-piece"
      title: "Para Design"
      description: "Validar rapidamente quais componentes existem, suas capacidades, restrições e boas práticas, evitando soluções fora do ecossistema."
    - icon: "link"
      title: "Para Desenvolvimento"
      description: "Orientação na implementação com APIs corretas, acessibilidade, estrutura de código, convenções de arquitetura e testes."
    - icon: "focus-target"
      title: "Para Design e Engenharia"
      description: "Uma única fonte de verdade, reduzindo divergências entre o que é projetado e o que é implementado."
  role: "Cocriei um piloto de documentação com IA (MCP + Cursor), que reduziu em 38% os atendimentos de Product Designers para tirar dúvidas de aplicação e regras de uso dos componentes. Estruturei a base de conhecimento usada pelas skills do Orquestra, organizando documentação, padrões, regras de componentes e diretrizes de uso para que designers e desenvolvedores obtivessem respostas contextualizadas e confiáveis durante todo o ciclo de desenvolvimento."
  impacts:
    - "Menor dependência do time de Design System"
    - "Maior aderência aos padrões do Orquestra"
    - "Menos retrabalho entre Design, Desenvolvimento e QA"
    - "Onboarding mais rápido de novos colaboradores"
    - "Implementações e documentação mais padronizadas"

learnings:
  eyebrow: "Aprendizados"
  title: "O que levo deste projeto"
  items:
    - title: "Implementação é parte do design"
      description: "Estar perto dos devs teve mais impacto na qualidade do que qualquer especificação isolada."
    - title: "Regras escalam, exceções não"
      description: "Lógicas sistêmicas como camadas, posição na paleta e inversão atendem novas marcas sem novos componentes."
    - title: "Dados mudam a conversa"
      description: "Medir adoção e entrega levou a discussão com a liderança da percepção para a evidência."
---

<!--
  Notas de produção (não são renderizadas no site).

  [CONFIRMAR]
  - Período das tabelas de QA e de tasks.
  - "6 tecnologias suportadas", mas a descrição lista 7 (React, Angular, Vue, CSS, Swift, Kotlin, Flutter).
  - Aprendizados: revisar na sua voz.

  Mídia (exportada em 28/11/2026 do Figma "Orquestra - Materials", página Presentation; completada até 640:379 sem cortar):
  | Decisão                     | Fonte no Figma "Orquestra - Materials" |
  |-----------------------------|----------------------------------------|
  | Cores pensadas em camadas   | 2:216458 · 2:216462 · 2:216467         |
  | Paletas com inversão        | 2:216512 (+ 2:216610 / 2:216755)       |
  | Inverse e Hybrid Mode       | 2:216643 · 2:216649                    |
  | Estados por sobreposição    | 2:216566                               |
  | Tipografia                  | 2:217004                               |
  As fotos de tela com os números de 2024/2025 não vão para o site: os gráficos são gerados pelos dados acima.
-->
