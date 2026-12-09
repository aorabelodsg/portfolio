---
# English version of index.md (same structure). Images are shared with the Portuguese page.
title: "Orquestra | BTG Pactual"
summary: "Evolving BTG Pactual's corporate Design System: 80+ accessible components and a single design and code foundation for 5 B2C products and 12+ White Label partners."
ogDescription: "BTG Pactual's Design System with 80+ components adopted by 110+ designers: 39% fewer UI incidents and implementation in 2 sprints instead of 4."
cover: "./images/cover.png"
coverAlt: "Orquestra components in Light and Dark Mode"
order: 1

company: "BTG Pactual"
period: "2021 — 2026"
hero:
  title: "Orquestra Design System"
  subtitle: "Scaling BTG Pactual's digital experience with a unified design and development platform."

reach:
  title: "Orquestra's reach"
  description: "More than a component library, Orquestra is a platform that connects teams, products and technologies around a shared language. Its evolution made it possible to scale digital experiences with consistency, efficiency and quality, supporting dozens of designers, products and partners across the BTG Pactual ecosystem."
  stats:
    - value: "80+"
      label: "Components"
      description: "A solid library of scalable, accessible components ready for different web and mobile contexts."
    - value: "110+"
      label: "Designers supported"
      description: "Ongoing support for teams through documentation, refinements, alignment sessions and collaborative evolution of the system."
    - value: "5"
      label: "BTG B2C products"
      description: "A standardized experience across customer-facing products, with visual and behavioral consistency throughout the journey."
    - value: "12+"
      label: "Partner products"
      description: "An adaptable architecture that allows visual identity customization without compromising the system's structural consistency."
    - value: "7"
      label: "Supported technologies"
      description: "React, Angular, Vue, CSS, Swift, Kotlin and Flutter sharing the same principles, tokens and components."
    - value: "2"
      label: "Native themes (Light & Dark)"
      description: "A consistent, accessible experience across contexts of use, with no parallel component maintenance."

challenge:
  eyebrow: "The challenge"
  title: "A single foundation for a growing ecosystem"
  paragraphs:
    - "As BTG Pactual's digital ecosystem grew, different products and teams started facing challenges with interface consistency and the maintenance of shared standards. Similar components were built in different ways, increasing rework and making product evolution slower and more expensive."
    - "At the same time, the expansion to new partners and White Label initiatives called for a solution that could balance standardization and flexibility, adapting visual identities without compromising the user experience."
    - "The challenge was to create a single, scalable foundation that would reduce inconsistencies, speed up development and support the continued growth of BTG Pactual's digital ecosystem."

role:
  eyebrow: "My role"
  title: "Between Figma and code"
  paragraphs:
    - "I was part of a Design System team of 4 designers, 1 QA and 5 developers."
    - "My main contribution was working side by side with Engineering: detailed handoffs to refine needs, define behaviors and states, and make sure what was specified in Figma reached the code faithfully."
  cards:
    - icon: "link"
      title: "Design ↔ Engineering"
      description: "Detailed handoffs, definition of behaviors and states, and QA validation in React, Angular, Vue, Swift, Kotlin and Flutter."
    - icon: "focus-target"
      title: "Interaction patterns"
      description: "Interface architecture and patterns used across the 5 B2C products and adapted for 12+ White Label partners."
    - icon: "puzzle-piece"
      title: "Component library"
      description: "80+ accessible (WCAG) components with Design Tokens, states and Light and Dark themes."
    - icon: "cog"
      title: "Governance"
      description: "Documentation, component management and tracking of adoption and delivery efficiency with Engineering."

decisions:
  eyebrow: "Key decisions"
  title: "System rules instead of per-brand exceptions"
  intro: "For White Labels and Dark Mode to work without changing components, Orquestra 2.0 was built on rules that hold for any brand and any mode."
  items:
    - title: "Colors designed in layers"
      description: "Background-base is always the first layer; neutral-base creates sections; Emphasis, Primary, Status and Support stack on top. Three scenarios (basic, intermediate and advanced) document how colors behave in each set of layers."
      image: "./images/camadas.png"
      imageLabel: "Layers: basic, intermediate and advanced"
    - title: "Tonal palettes with an inversion rule"
      description: "Each palette has 10 tones. The brand color at position 70 is promoted to primary-base and its inverse sits at 90; the extremes are reserved for backgrounds. The same rule mirrors the palette in Dark Mode, so any brand can enter the system and keep its contrast."
      image: "./images/paletas.png"
      imageLabel: "Building the colors"
    - title: "Inverse and Hybrid Mode"
      description: "Light and Dark can coexist on the same screen: when the Inverse variant is on, the component takes its opposite color, like a miniature of dark mode. Ideal for high-contrast elements such as the Floater."
      image: "./images/inverse.png"
      imageLabel: "Inverse and inverted scale"
    - title: "States by overlay"
      description: "Hover, Pressed and Disabled come from an overlay layer with opacity on top of the base color, working the same way in both modes. Keyboard focus uses dedicated outline tokens."
      image: "./images/estados.png"
      imageLabel: "State colors"
    - title: "Typography with clear roles"
      description: "A scale organized into roles (heading, body, caption, overline and button), applied through tokens. Comparing the current screen with Orquestra 2.0 shows the gain in hierarchy."
      image: "./images/tipografia.png"
      imageLabel: "Today vs Orquestra 2.0"

results:
  eyebrow: "Results"
  title: "A more stable Orquestra that is easier to use"
  intro:
    - "A Design System only creates value when what is in Figma is what reaches the user. My focus was following development closely: handoffs to refine requirements, definition of behaviors and states, and validation with QA on each platform."
    - "Comparing 2024 with 2025, the tracking data shared with Engineering showed more autonomous teams and higher-quality deliveries, with 80+ components adopted by 110+ designers."
  baseline: "2024"
  current: "2025"
  charts:
    - title: "Support requests"
      caption: "More maturity and efficiency: teams solving more on their own."
      groups:
        - { label: "Mobile", delta: -35, display: "−35%" }
        - { label: "Web", delta: -39, display: "−39%" }
    - title: "Bugs"
      caption: "Higher-quality deliveries."
      groups:
        - { label: "Mobile", delta: -56, display: "−56%" }
        - { label: "Web", delta: -16, display: "−16%" }
  note: "Approximate values. 2024 = baseline; 2025 bars are proportional to the change."

mcp:
  eyebrow: "Evolving with AI"
  title: "MCP: the Design System as an assistant"
  intro: "I took part in adopting the Model Context Protocol (MCP) as an intelligent layer on top of Orquestra's documentation. Combined with skills developed by the team, it lets people look up components, patterns, usage rules, accessibility and APIs right inside their workflow. Knowledge no longer depended only on the documentation or on the Design System team."
  cards:
    - icon: "puzzle-piece"
      title: "For Design"
      description: "Quickly check which components exist, their capabilities, constraints and best practices, avoiding solutions outside the ecosystem."
    - icon: "link"
      title: "For Development"
      description: "Implementation guidance with the right APIs, accessibility, code structure, architecture conventions and tests."
    - icon: "focus-target"
      title: "For Design and Engineering"
      description: "A single source of truth, reducing gaps between what is designed and what is implemented."
  role: "I co-created an AI documentation pilot (MCP + Cursor) that reduced Product Designer support requests about component usage and rules by 38%. I structured the knowledge base used by Orquestra's skills, organizing documentation, patterns, component rules and usage guidelines so designers and developers could get contextual, reliable answers throughout the development cycle."
  impacts:
    - "Less dependence on the Design System team"
    - "Stronger adherence to Orquestra's standards"
    - "Less rework between Design, Development and QA"
    - "Faster onboarding for new team members"
    - "More standardized implementations and documentation"

learnings:
  eyebrow: "Learnings"
  title: "What I take from this project"
  items:
    - title: "Implementation is part of design"
      description: "Being close to the devs had more impact on quality than any standalone specification."
    - title: "Rules scale, exceptions don't"
      description: "System logic such as layers, palette position and inversion serves new brands without new components."
    - title: "Data changes the conversation"
      description: "Measuring adoption and delivery moved the discussion with leadership from perception to evidence."
---
