# Builds the PT and EN résumé PDFs (ReportLab + Carlito), mirroring the layout of the Nov 2026 CV.
# Usage: py -3 -X utf8 cv_build.py <out_dir>
import sys, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping

HERE = os.path.dirname(os.path.abspath(__file__))
for v in ("Regular", "Bold", "Italic"):
    pdfmetrics.registerFont(TTFont(f"Carlito-{v}", os.path.join(HERE, "fonts", f"Carlito-{v}.ttf")))
addMapping("Carlito", 0, 0, "Carlito-Regular")
addMapping("Carlito", 1, 0, "Carlito-Bold")
addMapping("Carlito", 0, 1, "Carlito-Italic")
addMapping("Carlito", 1, 1, "Carlito-Bold")

INK, BLUE, GREY, SEP = HexColor("#1a1a1a"), HexColor("#1f4e79"), HexColor("#555555"), HexColor("#888888")
M = 57.4

S = {
    "name": ParagraphStyle("name", fontName="Carlito-Bold", fontSize=22, leading=25, textColor=INK, spaceAfter=3),
    "head": ParagraphStyle("head", fontName="Carlito-Regular", fontSize=11, leading=14.4, textColor=BLUE, spaceAfter=3),
    "contact": ParagraphStyle("contact", fontName="Carlito-Regular", fontSize=9.5, leading=12, textColor=GREY),
    "sec": ParagraphStyle("sec", fontName="Carlito-Bold", fontSize=12, leading=14, textColor=BLUE, spaceBefore=5.2, spaceAfter=2),
    "body": ParagraphStyle("body", fontName="Carlito-Regular", fontSize=10, leading=11.4, textColor=INK),
    "skill": ParagraphStyle("skill", fontName="Carlito-Regular", fontSize=10, leading=11.4, textColor=INK, leftIndent=9.9, spaceAfter=1),
    "role": ParagraphStyle("role", fontName="Carlito-Bold", fontSize=10.8, leading=12.7, textColor=INK, spaceBefore=4.2),
    "meta": ParagraphStyle("meta", fontName="Carlito-Italic", fontSize=9.5, leading=13.1, textColor=GREY),
    "intro": ParagraphStyle("intro", fontName="Carlito-Regular", fontSize=10, leading=11.4, textColor=INK, spaceAfter=1),
    "bullet": ParagraphStyle("bullet", fontName="Carlito-Regular", fontSize=10, leading=11.4, textColor=INK,
                             leftIndent=11.9, bulletIndent=0, bulletFontName="Carlito-Regular", bulletFontSize=10),
}


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build(d, path):
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=M, rightMargin=M, topMargin=28, bottomMargin=26,
                            title=d["meta_title"], author="Allan Rabelo", subject=d["subject"], creator="Allan Rabelo")
    f = []
    f.append(Paragraph(d["name"], S["name"]))
    sep = ' <font color="#888888">|</font> '
    f.append(Paragraph(sep.join(esc(x) for x in d["headline"]), S["head"]))
    c = d["contact"]
    f.append(Paragraph(
        f'{esc(c["location"])} | <a href="mailto:{c["email"]}">{c["email"]}</a> | '
        f'<a href="https://wa.me/5565984427295">WhatsApp +55 65 98442-7295</a> | '
        f'<a href="https://www.linkedin.com/in/aorabelo">linkedin.com/in/aorabelo</a> | '
        f'<a href="https://www.allanrabelo.com.br">allanrabelo.com.br</a>', S["contact"]))

    f.append(Paragraph(d["sec"]["summary"], S["sec"]))
    f.append(Paragraph(esc(d["summary"]), S["body"]))

    f.append(Paragraph(d["sec"]["skills"], S["sec"]))
    for title, items in d["skills"]:
        f.append(Paragraph(f"<b>{esc(title)}:</b> {esc(items)}", S["skill"]))

    f.append(Paragraph(d["sec"]["exp"], S["sec"]))
    for e in d["exp"]:
        head = f'{esc(e["role"])} — {esc(e["company"])}'
        if e.get("bullets") or e.get("intro"):
            block = [Paragraph(head, S["role"]), Paragraph(esc(e["meta"]), S["meta"])]
            if e.get("intro"):
                block.append(Paragraph(esc(e["intro"]), S["intro"]))
            bl = [Paragraph(esc(b), S["bullet"], bulletText="•") for b in e.get("bullets", [])]
            keep = block[:2] if e.get("intro") else block + bl[:1]
            f.append(KeepTogether(keep))
            f.extend(block[2:] + bl if e.get("intro") else bl[1:])
        else:
            f.append(KeepTogether([
                Paragraph(f'{head} <font name="Carlito-Italic" size="9.5" color="#555555">{esc(e["meta"])}</font>', S["role"]),
                Paragraph(esc(e["desc"]), S["body"])]))

    f.append(Paragraph(d["sec"]["edu"], S["sec"]))
    f.append(Paragraph(esc(d["edu"]), S["body"]))
    f.append(Paragraph(d["sec"]["cert"], S["sec"]))
    f.append(Paragraph(esc(d["cert"]), S["body"]))
    f.append(Paragraph(d["sec"]["lang"], S["sec"]))
    f.append(Paragraph(esc(d["lang"]), S["body"]))
    doc.build(f)


PT = {
    "meta_title": "Allan Rabelo — Currículo — Senior Product Designer",
    "subject": "Senior Product Designer",
    "name": "Allan Rabelo",
    "headline": ["Senior Product Designer", "Design Systems em escala (BTG Pactual)", "Product Discovery e Pesquisa",
                 "Estruturação de área de Design", "IA no processo de design"],
    "contact": {"location": "Cuiabá/MT", "email": "aorabelo.dsg@gmail.com"},
    "sec": {"summary": "RESUMO", "skills": "COMPETÊNCIAS", "exp": "EXPERIÊNCIA PROFISSIONAL",
            "edu": "FORMAÇÃO ACADÊMICA", "cert": "CURSOS E CERTIFICAÇÕES", "lang": "IDIOMAS"},
    "summary": "Senior Product Designer com mais de 15 anos de experiência em Product Design, UX e UI de produtos digitais complexos desktop e mobile, em mobilidade, fintech, SaaS de IA e agritech. Atuo como referência técnica em Design: estruturo áreas e processos, faço mentoria de designers, dissemino a cultura centrada no usuário e elevo a maturidade de Design nas organizações. Conecto usuário, negócio e tecnologia com discovery, pesquisas, testes de usabilidade, cocriação (Design Thinking e Design Sprint) e decisões data-driven, e construo com stakeholders e lideranças narrativas que transformam estratégia em direcionamentos práticos. Resultados: NPS de 6 para 8 e -15% de chamados de suporte (Stilingue); Design System adotado por mais de 110 designers, com -39% de incidentes de interface (BTG Pactual); primeira versão de app de logística usado por ~100 mil caminhoneiros (Carguero).",
    "skills": [
        ("Liderança técnica e cultura", "Referência técnica em Product Design, mentoria de designers, feedbacks técnicos, treinamentos e trocas, cultura e maturidade de Design, DesignOps, influência e comunicação com stakeholders e lideranças, storytelling com dados"),
        ("Product Design", "Product Discovery, UX Design, UI Design, design de interação, arquitetura da informação, jornadas, fluxos de navegação, protótipos de baixa, média e alta fidelidade, interfaces desktop e mobile, handoff"),
        ("Pesquisa, dados e cocriação", "Pesquisa com usuários (UX Research), entrevistas, testes de usabilidade, validações com usuários e stakeholders, Design Thinking, Design Sprint, dinâmicas colaborativas e cocriação, experimentação, benchmark, métricas de produto e de experiência, NPS, decisões data-driven"),
        ("Design Systems", "Design Systems, Styleguides, bibliotecas de componentes, Design Tokens, temas Light/Dark, acessibilidade digital (WCAG), documentação, governança"),
        ("Ferramentas e IA", "Figma, Sketch, Adobe XD, Miro, Figma Make, Google Analytics, Hotjar, Azure DevOps, Power Automate, Claude, MCP, Cursor, VS Code, MUI (React), IA Generativa"),
        ("Métodos ágeis", "Scrum, Kanban, Lean Inception, cerimônias ágeis, times multidisciplinares com Produto e Engenharia"),
    ],
    "exp": [
        {"role": "Especialista em Product Design", "company": "Grupo Agromave", "meta": "set. 2026 – atual | Sorriso/MT (híbrido)", "bullets": [
            "Único designer do grupo e referência técnica de Design: estruturo a área do zero em parceria com Tecnologia, definindo processos, rituais e diretrizes para atender as 6 empresas do grupo.",
            "Analiso as plataformas atuais para orientar a refatoração: mapeio problemas de usabilidade e consistência e priorizo melhorias junto com Tecnologia e negócio.",
            "Organizei o fluxo de demandas entre Design e Desenvolvimento no Azure DevOps (Azure Boards), com entrada por formulário e automações no Power Automate: cada pedido tem dono e status visíveis, do pedido até a entrega.",
            "Lidero a criação da biblioteca de componentes em MUI (React) com Design Tokens para as 6 marcas do grupo, estruturada com Claude e MCP como base para a implementação em código.",
            "Conduzi de ponta a ponta o redesenho do site institucional do grupo, integrando o conteúdo de todas as empresas: levantamento de requisitos com stakeholders, estruturação de conteúdo, prototipação em alta fidelidade e handoff. Resultado: +17% de leads de clientes no primeiro mês após o lançamento.",
            "Prototipo em alta fidelidade com IA Generativa (Claude e MCP), no Figma e no VS Code, usando componentes reais do Design System, o que reduziu em 45% o tempo de prototipação até a versão final.",
        ]},
        {"role": "Product Designer Freelancer | UX/UI e Prototipação com IA", "company": "Autônomo", "meta": "jun. 2026 – set. 2026 | Cuiabá/MT (remoto)", "bullets": [
            "Prototipei em alta fidelidade com IA Generativa (Claude e MCP) no Figma, reduzindo o prazo de entrega dos projetos de 3 para 2 meses (-33%).",
            "Atuei em 3 projetos: 2 sites institucionais para clientes de saúde e bem-estar e 1 marketplace de imóveis rurais (app mobile e web), no qual conduzi o design de ponta a ponta, do discovery à UI final: busca com filtros, cadastro de anúncios, contato com o anunciante, pagamento e compra de créditos.",
            "Levantei requisitos com os clientes e estruturei conteúdo e hierarquia de informação, traduzindo objetivos de negócio em escopo, fluxos e prioridades de cada projeto.",
            "Colaborei com o desenvolvedor parceiro em especificações e num handoff contínuo, sem gaps entre design e desenvolvimento, chegando a quase zero ajustes após a implementação.",
        ]},
        {"role": "Senior Product Designer | Design Systems & Design Ops", "company": "BTG Pactual", "meta": "nov. 2021 – jun. 2026 | São Paulo/SP (remoto)",
         "intro": "Entrei no projeto do Orquestra em 2021 como consultor via Verx Tecnologia e Inovação e fui efetivado no BTG Pactual após 1 ano e 2 meses.", "bullets": [
            "Estruturei o Orquestra, Design System e Styleguide com mais de 80 componentes (múltiplos estados, temas Light/Dark, Design Tokens e acessibilidade WCAG), adotado por mais de 110 designers em 5 produtos B2C e mais de 12 white labels.",
            "Atuei como referência técnica para os times de Design: orientei designers na aplicação dos componentes e padrões e cocriei um piloto de documentação com IA (MCP + Cursor), que reduziu em 38% os atendimentos de dúvidas de uso.",
            "Influenciei lideranças e priorização com dashboards de adoção e entrega, construindo recomendações baseadas em dados para o roadmap do Design System.",
            "Com Engenharia, reduzi divergências entre Design e código: -39% de incidentes de interface e tempo do design à implementação reduzido de 4 para 2 sprints.",
            "Analisei testes de usabilidade com o time de Research e transformei os achados em evoluções de componentes, padrões de interação, microinterações e especificações de motion.",
        ]},
        {"role": "Senior Product Designer | Analytics Platform", "company": "Stilingue", "meta": "jun. 2019 – nov. 2021 | São Paulo/SP", "bullets": [
            "Liderei a evolução da experiência na squad de atendimento: analisei chamados de suporte, métricas e feedback de Customer Success, identifiquei oportunidades de alto impacto e conduzi as soluções da ideação à implementação. Resultado: -15% de chamados de suporte e NPS de 6 para 8.",
            "Embasei as decisões de UX/UI com Product Discovery, entrevistas, dados históricos de retenção e comportamento e testes de usabilidade, redesenhando jornadas com protótipos em diferentes níveis de fidelidade e conectando dores dos usuários a requisitos técnicos.",
            "Criei o primeiro Design System da empresa: apresentei o business case às lideranças para aprovação do projeto e da adoção do Figma, e estruturei fundamentos, Design Tokens, biblioteca de componentes, padrões e documentação. Resultado: mais de 30 componentes no produto e o módulo de Setup refeito com o Design System.",
        ]},
        {"role": "Product Designer", "company": "Easy Carros (mobilidade e gestão de frotas)", "meta": "jan. 2019 – jun. 2019 | São Paulo/SP", "bullets": [
            "Conduzi o Product Discovery de um produto novo para gestão de frotas, com escopo aberto: levantamento de requisitos, pesquisa com clientes e formulação de hipóteses de solução.",
            "Fiz entrevistas e testes de usabilidade com clientes e transformei os achados em melhorias priorizadas por impacto em usabilidade e eficiência operacional.",
            "Estruturei com Atendimento, Produto e Desenvolvimento um fluxo de triagem e priorização de solicitações, reduzindo o ruído operacional.",
        ]},
        {"role": "Product Designer", "company": "Nuvem Tecnologia", "meta": "out. 2016 – dez. 2018 | Cuiabá/MT", "bullets": [
            "Conduzi o design da primeira versão do Carguero (joint venture Amaggi + Louis Dreyfus), plataforma de logística e transporte de cargas, com app mobile e backoffice web: ~100 mil caminhoneiros conectados e mais de 500 mil viagens.",
            "Liderei o Product Discovery de ponta a ponta: pesquisa de campo, visitas e entrevistas com clientes e stakeholders, personas, jornadas do usuário, arquitetura da informação, fluxos e prototipação, incluindo onboarding para múltiplos perfis de usuário.",
            "Facilitei workshops de cocriação e dinâmicas colaborativas com clientes estratégicos (Amaggi, Bayer e Louis Dreyfus), transformando processos operacionais e desafios de negócio em requisitos de produto e oportunidades de UX.",
            "Projetei e evoluí apps nativos iOS/Android e plataformas web, aplicando Human Interface Guidelines e Material Design.",
        ]},
        {"role": "Designer | Diretor de arte", "company": "Mercatto Comunicação", "meta": "fev. 2016 – out. 2016 | Cuiabá/MT", "desc": "Direção de arte e design visual para campanhas e peças digitais de clientes da agência."},
        {"role": "UX/UI Designer | E-commerce Products", "company": "Admatic | B2W Digital", "meta": "mar. 2014 – fev. 2016 | Rio de Janeiro/RJ", "desc": "Interfaces, jornadas e protótipos para plataformas de e-commerce de grande escala, com foco em usabilidade e conversão, em times multidisciplinares."},
        {"role": "UI Designer", "company": "Videolog.tv", "meta": "dez. 2012 – dez. 2013 | Rio de Janeiro/RJ", "desc": "Interfaces e protótipos para a evolução da plataforma de vídeos, com o time de desenvolvimento."},
        {"role": "UI Designer", "company": "Mosaico", "meta": "mar. 2011 – dez. 2012 | Rio de Janeiro/RJ", "desc": "Interfaces para zoom.com.br e mundi.com.br, plataformas web de grande audiência, com foco em usabilidade."},
    ],
    "edu": "Design, Comunicação Visual — Pontifícia Universidade Católica do Rio de Janeiro (PUC-Rio) | 2006 – 2011",
    "cert": "Design Systems — Meiuca (2020) | Product Manager — Product Arena (2018) | Inception Enxuta e Gestão Ágil — Hiflex (2017)",
    "lang": "Português (nativo) | Inglês (intermediário)",
}

EN = {
    "meta_title": "Allan Rabelo — Résumé — Senior Product Designer",
    "subject": "Senior Product Designer",
    "name": "Allan Rabelo",
    "headline": ["Senior Product Designer", "Design Systems at Scale (BTG Pactual)", "Product Discovery & Research",
                 "Building Design Functions", "AI in the Design Process"],
    "contact": {"location": "Brazil", "email": "aorabelo.dsg@gmail.com"},
    "sec": {"summary": "SUMMARY", "skills": "SKILLS", "exp": "PROFESSIONAL EXPERIENCE",
            "edu": "EDUCATION", "cert": "COURSES &amp; CERTIFICATIONS", "lang": "LANGUAGES"},
    "summary": "Senior Product Designer with 15+ years of experience in Product Design, UX and UI for complex desktop and mobile digital products, across mobility, fintech, AI SaaS and agritech. I act as a technical reference in Design: I structure teams and processes, mentor designers, spread a user-centered culture and raise Design maturity across organizations. I connect users, business and technology through discovery, research, usability testing, co-creation (Design Thinking and Design Sprint) and data-driven decisions, and I build narratives with stakeholders and leadership that turn strategy into practical direction. Results: NPS from 6 to 8 and -15% support tickets (Stilingue); Design System adopted by 110+ designers, with -39% UI incidents (BTG Pactual); first version of a logistics app used by ~100,000 truck drivers (Carguero).",
    "skills": [
        ("Technical leadership & culture", "Technical reference in Product Design, designer mentoring, technical feedback, training and knowledge sharing, Design culture and maturity, DesignOps, influence and communication with stakeholders and leadership, data storytelling"),
        ("Product Design", "Product Discovery, UX Design, UI Design, interaction design, information architecture, journeys, navigation flows, low-, mid- and high-fidelity prototypes, desktop and mobile interfaces, handoff"),
        ("Research, data & co-creation", "User research (UX Research), interviews, usability testing, validation with users and stakeholders, Design Thinking, Design Sprint, collaborative sessions and co-creation, experimentation, benchmarking, product and experience metrics, NPS, data-driven decisions"),
        ("Design Systems", "Design Systems, Styleguides, component libraries, Design Tokens, Light/Dark themes, digital accessibility (WCAG), documentation, governance"),
        ("Tools & AI", "Figma, Sketch, Adobe XD, Miro, Figma Make, Google Analytics, Hotjar, Azure DevOps, Power Automate, Claude, MCP, Cursor, VS Code, MUI (React), Generative AI"),
        ("Agile methods", "Scrum, Kanban, Lean Inception, agile ceremonies, cross-functional teams with Product and Engineering"),
    ],
    "exp": [
        {"role": "Product Design Specialist", "company": "Grupo Agromave", "meta": "Sep 2026 – Present | Sorriso, MT, Brazil (hybrid)", "bullets": [
            "Sole designer in the group and its technical reference in Design: building the Design function from scratch in partnership with Technology, defining processes, rituals and guidelines to serve the group's 6 companies.",
            "Analyzing the current platforms to guide their refactoring: mapping usability and consistency issues and prioritizing improvements with Technology and business teams.",
            "Organized the demand flow between Design and Development in Azure DevOps (Azure Boards), with form-based intake and Power Automate automations: every request has a visible owner and status, from request to delivery.",
            "Leading the creation of an MUI (React) component library with Design Tokens for the group's 6 brands, structured with Claude and MCP as the foundation for code implementation.",
            "Led the end-to-end redesign of the group's corporate website, bringing together content from all group companies: requirements gathering with stakeholders, content structuring, high-fidelity prototyping and handoff. Result: +17% customer leads in the first month after launch.",
            "Prototyping in high fidelity with Generative AI (Claude and MCP), in Figma and VS Code, using real Design System components, which cut prototyping time to the final version by 45%.",
        ]},
        {"role": "Freelance Product Designer | UX/UI & AI-Powered Prototyping", "company": "Self-employed", "meta": "Jun 2026 – Sep 2026 | Cuiabá, MT, Brazil (remote)", "bullets": [
            "Prototyped in high fidelity with Generative AI (Claude and MCP) in Figma, reducing project delivery time from 3 to 2 months (-33%).",
            "Delivered 3 projects: 2 corporate websites for health and wellness clients and 1 rural real estate marketplace (mobile app and web), where I led design end to end, from discovery to final UI: filtered search, listing creation, contact with the advertiser, payment and credit purchase.",
            "Gathered requirements with clients and structured content and information hierarchy, translating business goals into scope, flows and priorities for each project.",
            "Worked with the partner developer on specs and continuous handoff, with no gaps between design and development, reaching near-zero post-implementation adjustments.",
        ]},
        {"role": "Senior Product Designer | Design Systems & Design Ops", "company": "BTG Pactual", "meta": "Nov 2021 – Jun 2026 | São Paulo, Brazil (remote)",
         "intro": "Joined the Orquestra project in 2021 as a consultant through Verx Tecnologia e Inovação and was hired by BTG Pactual after 1 year and 2 months.", "bullets": [
            "Structured Orquestra, a Design System and Styleguide with 80+ components (multiple states, Light/Dark themes, Design Tokens and WCAG accessibility), adopted by 110+ designers across 5 B2C products and 12+ white labels.",
            "Acted as a technical reference for Design teams: guided designers on applying components and patterns and co-created an AI documentation pilot (MCP + Cursor) that reduced usage questions by 38%.",
            "Influenced leadership and prioritization with adoption and delivery dashboards, building data-driven recommendations for the Design System roadmap.",
            "Partnered with Engineering to reduce design–code discrepancies: -39% UI incidents and design-to-implementation time cut from 4 to 2 sprints.",
            "Analyzed usability tests with the Research team and turned findings into component improvements, interaction patterns, micro-interactions and motion specs.",
        ]},
        {"role": "Senior Product Designer | Analytics Platform", "company": "Stilingue", "meta": "Jun 2019 – Nov 2021 | São Paulo, Brazil", "bullets": [
            "Led the evolution of the experience in the customer support squad: analyzed support tickets, metrics and Customer Success feedback, identified high-impact opportunities and took solutions from ideation to implementation. Result: -15% support tickets and NPS from 6 to 8.",
            "Grounded UX/UI decisions in Product Discovery, interviews, historical retention and behavior data, and usability testing, redesigning journeys with prototypes at different fidelity levels and connecting user pain points to technical requirements.",
            "Created the company's first Design System: presented the business case to leadership to approve the project and the adoption of Figma, and structured foundations, Design Tokens, component library, patterns and documentation. Result: 30+ components in the product and the Setup module rebuilt with the Design System.",
        ]},
        {"role": "Product Designer", "company": "Easy Carros (mobility and fleet management)", "meta": "Jan 2019 – Jun 2019 | São Paulo, Brazil", "bullets": [
            "Led Product Discovery for a new fleet management product with open scope: requirements gathering, client research and formulation of solution hypotheses.",
            "Ran interviews and usability tests with clients and turned findings into improvements prioritized by impact on usability and operational efficiency.",
            "Set up, with Support, Product and Development, a triage and prioritization flow for customer requests, reducing operational noise.",
        ]},
        {"role": "Product Designer", "company": "Nuvem Tecnologia", "meta": "Oct 2016 – Dec 2018 | Cuiabá, MT, Brazil", "bullets": [
            "Led the design of the first version of Carguero (Amaggi + Louis Dreyfus joint venture), a freight logistics and transportation platform with a mobile app and a web back office: ~100,000 truck drivers connected and 500,000+ trips.",
            "Led end-to-end Product Discovery: field research, client and stakeholder visits and interviews, personas, user journeys, information architecture, flows and prototyping, including onboarding for multiple user profiles.",
            "Facilitated co-creation workshops and collaborative sessions with key clients (Amaggi, Bayer and Louis Dreyfus), turning operational processes and business challenges into product requirements and UX opportunities.",
            "Designed and evolved native iOS/Android apps and web platforms, applying Human Interface Guidelines and Material Design.",
        ]},
        {"role": "Designer | Art Director", "company": "Mercatto Comunicação", "meta": "Feb 2016 – Oct 2016 | Cuiabá, MT, Brazil", "desc": "Art direction and visual design for client campaigns and digital assets at the agency."},
        {"role": "UX/UI Designer | E-commerce Products", "company": "Admatic | B2W Digital", "meta": "Mar 2014 – Feb 2016 | Rio de Janeiro, Brazil", "desc": "Interfaces, journeys and prototypes for large-scale e-commerce platforms, focused on usability and conversion, within cross-functional teams."},
        {"role": "UI Designer", "company": "Videolog.tv", "meta": "Dec 2012 – Dec 2013 | Rio de Janeiro, Brazil", "desc": "Interfaces and prototypes to evolve the video platform, with the development team."},
        {"role": "UI Designer", "company": "Mosaico", "meta": "Mar 2011 – Dec 2012 | Rio de Janeiro, Brazil", "desc": "Interfaces for zoom.com.br and mundi.com.br, high-traffic web platforms, focused on usability."},
    ],
    "edu": "Design, Visual Communication — Pontifical Catholic University of Rio de Janeiro (PUC-Rio) | 2006 – 2011",
    "cert": "Design Systems — Meiuca (2020) | Product Manager — Product Arena (2018) | Lean Inception & Agile Management — Hiflex (2017)",
    "lang": "Portuguese (native) | English (intermediate)",
}

if __name__ == "__main__":
    out = sys.argv[1]
    build(PT, os.path.join(out, "Allan_Rabelo_Curriculo_Senior_Product_Designer_PT.pdf"))
    build(EN, os.path.join(out, "Allan_Rabelo_Resume_Senior_Product_Designer_EN.pdf"))
    print("ok")
