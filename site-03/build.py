#!/usr/bin/env python3
"""Gera as páginas estáticas do site da Conttech.
Edite os textos aqui e rode:  python3 build.py
"""
from pathlib import Path

ROOT = Path(__file__).parent

PORTAL = "https://vip.acessorias.com/conttechcontadoresassociados"
PORTAL_ANTIGO = "https://contabildataapp.azurewebsites.net/Account/Login"
PLAY = "https://play.google.com/store/apps/details?id=com.conttechcontadoresassociados"
APPLE = "https://apps.apple.com/br/app/conttech-contadores-associados/id1621523410"
EMISSOR = "https://emissorfiscal.conttechca.com.br/login"
DAS = "http://www8.receita.fazenda.gov.br/SimplesNacional/Aplicacoes/ATSPO/pgmei.app/Identificacao"
WA = "https://api.whatsapp.com/send?phone=5547933895320&text=Ol%C3%A1,%20Conttech%20Contadores%20Associados!%20Encontrei%20seu%20contato%20no%20site."
FB = "https://www.facebook.com/ecforgcont/"
IG = "https://www.instagram.com/conttechca/"
EMAIL = "contato@conttechca.com.br"
TEL = "(47) 3511-2387"
TEL_LINK = "tel:+554735112387"
WA_NUM = "(47) 93389-5320"
ENDERECO = "Rua Urussanga, 1217, Bucarein, Joinville/SC, CEP 89202-400"
HORARIO = "Seg. a Sex., 08:00 às 12:00 e 13:30 às 18:00"

# ---------------------------------------------------------------- ícones
I = {
 "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M8 7h9v9"/></svg>',
 "right": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "chev": '<svg class="chev" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.8"><path d="m3 4.5 3 3 3-3"/></svg>',
 "user": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/></svg>',
 "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 "tel": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
 "folder": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/></svg>',
 "bell": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9M13.7 21a2 2 0 0 1-3.4 0"/></svg>',
 "chat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.8 7L3 21l2-6.2A8 8 0 1 1 21 12z"/></svg>',
 "receipt": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 2v20l3-2 2 2 2-2 2 2 2-2 3 2V2l-3 2-2-2-2 2-2-2-2 2z"/><path d="M9 8h6M9 12h6M9 16h3"/></svg>',
 "zap": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2 3 14h9l-1 8 10-12h-9z"/></svg>',
 "cloud": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M17.5 19H9a7 7 0 1 1 6.7-9h1.8a4.5 4.5 0 1 1 0 9z"/></svg>',
 "fb": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M14 8.5V6.6c0-.9.6-1.1 1-1.1h2.6V1.6L14.1 1.6C10.3 1.6 9.5 4.4 9.5 6.2v2.3H7v4h2.5V22.4h4.5V12.5h3.3l.5-4z"/></svg>',
 "ig": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 1 1 12 21.8zm8.4-18.2A11.8 11.8 0 0 0 1.8 17.9L.1 24l6.3-1.6A11.8 11.8 0 0 0 23.8 12c0-3.2-1.2-6.1-3.4-8.4z"/></svg>',
 "android": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M3.6 1.8 13.8 12 3.6 22.2c-.4-.2-.6-.7-.6-1.2V3c0-.5.2-1 .6-1.2zm11 11 2.4 2.4-11 6.3 8.6-8.7zm3.4-3.5 2.6 1.5c.7.4.7 1.4 0 1.8L18 14.1 15.4 12zM5.9 2.5l11 6.3-2.3 2.3z"/></svg>',
 "apple": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M16.4 12.6c0-2.7 2.2-4 2.3-4.1-1.3-1.8-3.2-2.1-3.9-2.1-1.7-.2-3.2 1-4.1 1-.8 0-2.1-1-3.5-.9-1.8 0-3.5 1.1-4.4 2.7-1.9 3.3-.5 8.2 1.4 10.9.9 1.3 2 2.8 3.4 2.7 1.4-.1 1.9-.9 3.5-.9s2.1.9 3.5.9c1.5 0 2.4-1.3 3.3-2.7 1-1.5 1.5-3 1.5-3.1-.1 0-2.9-1.1-3-4.4zM13.8 4.5c.7-.9 1.3-2.2 1.1-3.5-1.1 0-2.4.7-3.2 1.6-.7.8-1.3 2.1-1.1 3.3 1.2.1 2.4-.6 3.2-1.4z"/></svg>',
}

# ---------------------------------------------------------------- dados
SERVICOS = [
  ("contabil", "Assessoria Contábil",
   "Procedimentos contábeis na elaboração de balanços, demonstrativos financeiros, relatórios gerenciais e índices de desempenho do negócio, dando base segura para a tomada de decisão do empreendedor."),
  ("trabalhista", "Assessoria Trabalhista",
   "Gestão do corpo funcional da sua empresa, cuidando de todo o processo de admissão, manutenção e demissão, com acompanhamento preventivo para evitar passivos trabalhistas."),
  ("legal", "Assessoria Legal",
   "Análise, estudo e execução da abertura de empresas, com indicação do melhor enquadramento tributário, viabilidade do negócio, pesquisa de mercado, gestão financeira e caminhos para otimizar custos e gerar receitas."),
  ("fiscal", "Assessoria Fiscal",
   "Assessoria para um planejamento tributário eficiente, com foco em economia de impostos, custos e despesas ao longo de toda a vida da empresa."),
  ("abertura", "Abertura de Empresa",
   "Abertura, alteração contratual e fechamento de empresas. Conduzimos você por todo o processo burocrático, do registro à regularização."),
]

DIFERENCIAIS = [
  ("Otimização do tempo", "Com a contabilidade em boas mãos, os gestores podem se dedicar ao que importa: manter e conquistar clientes."),
  ("Maior lucratividade", "Análise completa das principais causas de perdas da empresa, com medidas corretivas para melhorar o resultado."),
  ("Redução de custos", "Menos gastos com pessoal administrativo e encargos trabalhistas, com a mesma qualidade de gestão."),
  ("Suporte ágil e eficiente", "Orientação preventiva e apoio estratégico por reunião, e-mail, site e telefone, sempre que você precisar."),
]

SLOGANS = [
  "Contabilidade Consultiva Personalizada", "Reduza Custos e Otimize Processos",
  "Cresça com Nossas Estratégias Financeiras", "Transforme Sua Gestão Contábil",
  "Resultados Concretos para o seu negócio",
]

CLIENTES = [
  ("Iron Maker Cross & Musculação", "https://www.instagram.com/ironmaker.cross.musculacao/"),
  ("Grupo Towers", "https://grupotowers.com.br"),
  ("Ará Móveis Aramados", "https://aramoveisaramados.com.br"),
  ("Cebola Adesivos", "https://www.instagram.com/cebolaadesivos/"),
  ("Arete Línguas", "https://www.instagram.com/aretelinguas/"),
  ("Boico", "https://boico.com.br"),
  ("Armonia Consultoria", "https://armoniaconsultoria.com.br"),
  ("Muito Mais Café", "https://muitomaiscafe.com"),
  ("Dr. Felipe Becker – Psiquiatra", "https://taggo.one/felipebeckerpsiquiatra"),
  ("Check and Trace", "https://checkandtrace.com/pt/"),
  ("Ecoa Energias", "https://ecoaenergias.com.br"),
  ("Neurovie", "https://neurovie.org"),
  ("Perito Bombas", "https://peritobombas.com.br"),
  ("PWM do Brasil", "https://pwmdobrasil.com.br"),
  ("Grupo Elev", "https://grupoelev.com"),
  ("Estanvile", "https://estanvile.com.br"),
  ("ODA Fitness Instituto", "https://odafitnessinstituto.com"),
]

LINKS = [
 ("contabeis", "Links Contábeis", [
  ("Receita Federal","http://www.receita.fazenda.gov.br/"),("Sefaz/SC","http://www.sef.sc.gov.br/"),
  ("Governo do Estado de SC","http://www.sc.gov.br/"),("PGFN","http://www.pgfn.fazenda.gov.br/"),
  ("Previdência Social","http://www.previdencia.gov.br/"),("Junta Comercial/SC","http://www.jucesc.sc.gov.br/"),
  ("CLT","http://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm"),("CBO","http://consulta.mte.gov.br/empregador/cbo/procuracbo/"),
  ("Tabela TIPI","http://sijut.fazenda.gov.br/netahtml/sijut/SijutIntAsp/ATTIPI00.htm"),("Sintegra","http://www.sintegra.gov.br/"),
  ("Suframa","http://www.suframa.gov.br/"),("Ministério do Trabalho","http://www.mte.gov.br/"),
  ("Sescon/SC","http://sesconsc.org.br/"),("IOB","http://www.iobonlineregulatorio.com.br/pages/core/login.jsf"),
  ("SPED","http://www1.receita.fazenda.gov.br/"),("NFe","http://www.nfe.fazenda.gov.br/portal/principal.aspx"),
  ("CFC","http://portalcfc.org.br/"),("CRC/SC","http://www.crcsc.org.br/")]),
 ("tributarios", "Links Tributários", [
  ("Modelos de Documentos","https://ondatta.com.br/contabil/modelos_documentos/"),("Agenda Tributária","https://ondatta.com.br/contabil/agenda-tributaria/"),
  ("Certidões Negativas","https://ondatta.com.br/contabil/certidoes_negativas/"),("Facilitador Contábil","https://ondatta.com.br/contabil/facilitador_contabil/"),
  ("Formulários","https://ondatta.com.br/contabil/formularios/"),("Tabelas Práticas","https://ondatta.com.br/contabil/tabelas_praticas/")]),
 ("financeiros", "Links Financeiros", [
  ("Débit – aplicativos, tabelas e outros","http://www.calculos.com/"),
  ("Selic","http://idg.receita.fazenda.gov.br/orientacao/tributaria/pagamentos-e-parcelamentos/taxa-de-juros-selic"),
  ("Reajuste de Aluguel","http://www.calculos.com/aluguel10.php"),
  ("Febraban","http://www.febraban.org.br/")]),
 ("diversos", "Links Diversos", [
  ("DAS / MEI (PGMEI)", DAS),("Cálculos","http://www.calculos.com.br/"),
  ("Portal da Legislação","http://www4.planalto.gov.br/legislacao")]),
 ("juridicos", "Links Jurídicos", [
  ("Supremo Tribunal Federal","http://www.stf.jus.br/"),("Superior Tribunal de Justiça","http://www.stj.jus.br/"),
  ("Tribunal de Justiça/SC","http://www.tjsc.jus.br/"),("Conselho da Justiça Federal","http://www.cjf.jus.br/cjf"),
  ("Tribunal Superior do Trabalho","http://www.tst.jus.br/"),("TRT/SC","http://www.trt12.jus.br/"),
  ("Tribunal Superior Eleitoral","http://www.tse.jus.br/"),("TRE/SC","http://www.tre-sc.jus.br/"),
  ("Constituição","http://www.planalto.gov.br/ccivil_03/Constituicao/Constituicao.htm"),("Portal da Legislação","http://www4.planalto.gov.br/legislacao"),
  ("Legislação por Assunto","http://idg.receita.fazenda.gov.br/acesso-rapido/legislacao/legislacao-por-assunto/legislacao-por-assuntos"),
  ("Leis Ordinárias","http://www.planalto.gov.br/ccivil_03/LEIS/_Lei-Ordinaria.htm"),
  ("Leis Complementares","http://www.planalto.gov.br/ccivil_03/Leis/LCP/Quadro_Lcp.htm"),
  ("Decretos","http://www4.planalto.gov.br/legislacao/legislacao-1/decretos1"),
  ("Decretos-Leis","http://www4.planalto.gov.br/legislacao/legislacao-1/decretos-leis"),
  ("Projetos de Lei","http://www.camara.gov.br/internet/sileg/"),
  ("Medidas Provisórias","http://www4.planalto.gov.br/legislacao/legislacao-1/medidas-provisorias"),
  ("Códigos","http://www4.planalto.gov.br/legislacao/legislacao-1/codigos-1"),
  ("Jurisprudência","http://www.stf.jus.br/portal/jurisprudencia/pesquisarJurisprudencia.asp"),
  ("Acompanhamento Processual","https://ww2.stj.jus.br/processo/pesquisa/?src=1.2.1"),("OAB Federal","http://www.oab.org.br/")]),
 ("bancarios", "Links Bancários", [
  ("Caixa Econômica Federal","http://www.caixa.gov.br/"),("Banco do Brasil","https://www.bb.com.br/"),
  ("Banco Central do Brasil","https://www.bcb.gov.br/"),("BNDES","http://www.bndes.gov.br/"),
  ("Itaú","https://www.itau.com.br/"),("Banco Santander","http://www.santander.com.br/"),("Bradesco","https://www.bradesco.com.br/")]),
]

# ---------------------------------------------------------------- layout
def ext(url):  # link externo
    return f'href="{url}" target="_blank" rel="noopener"'

def head(title, desc):
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0b1f4b">
<link rel="icon" href="img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>'''

def header(active):
    def a(href, label, key):
        cls = ' class="active"' if key == active else ''
        return f'<li><a href="{href}"{cls}>{label}</a></li>'
    area_active = ' class="active"' if active in ("portal", "app", "emissor") else ''
    return f'''
<div class="topbar"><div class="wrap">
  <div class="tb-left">
    <a href="mailto:{EMAIL}">{EMAIL}</a>
    <a href="{TEL_LINK}">{TEL}</a>
    <span>{ENDERECO}</span>
  </div>
  <div class="tb-left"><a {ext(DAS)}>DAS / MEI</a><a {ext(IG)}>Instagram</a><a {ext(FB)}>Facebook</a></div>
</div></div>
<header class="header" id="header"><div class="wrap nav">
  <a class="brand" href="index.html" aria-label="Conttech – início"><img src="img/logo.png" alt="Conttech Contadores Associados" width="144" height="40"></a>
  <ul class="menu" id="menu">
    {a("index.html","Início","home")}
    {a("sobre.html","Sobre","sobre")}
    {a("servicos.html","Serviços","servicos")}
    <li class="has-drop"><button type="button"{area_active} aria-haspopup="true">Área do Cliente {I["chev"]}</button>
      <div class="drop">
        <a href="portal.html"><span class="ico">{I["user"]}</span><span><strong>Portal do Cliente</strong><small>Documentos, guias e solicitações</small></span></a>
        <a href="aplicativo.html"><span class="ico">{I["phone"]}</span><span><strong>Aplicativo Conttech</strong><small>Android e iPhone</small></span></a>
        <a href="emissor.html"><span class="ico">{I["receipt"]}</span><span><strong>Emissor de Notas</strong><small>Emita suas notas fiscais</small></span></a>
      </div>
    </li>
    {a("links.html","Links Úteis","links")}
    {a("trabalhe-conosco.html","Trabalhe Conosco","trabalhe")}
    {a("contato.html","Contato","contato")}
  </ul>
  <div class="nav-cta">
    <a class="btn btn-dark" {ext(PORTAL)}>{I["user"]} Portal do Cliente</a>
    <button class="burger" id="burger" aria-label="Abrir menu"><span></span></button>
  </div>
</div></header>
<main>'''

def footer():
    return f'''
</main>
<footer class="footer"><div class="wrap">
  <div class="footer-top">
    <div>
      <a class="f-logo" href="index.html"><img src="img/logo-white.png" alt="Conttech Contadores Associados"></a>
      <p>Muito mais que contabilidade: soluções completas para a sua empresa, desde 2012 em Joinville e região.</p>
      <div class="social">
        <a {ext(IG)} aria-label="Instagram">{I["ig"]}</a>
        <a {ext(FB)} aria-label="Facebook">{I["fb"]}</a>
        <a {ext(WA)} aria-label="WhatsApp">{I["wa"]}</a>
      </div>
    </div>
    <div>
      <h4>Empresa</h4>
      <ul><li><a href="sobre.html">Sobre nós</a></li><li><a href="servicos.html">Serviços</a></li><li><a href="links.html">Links úteis</a></li><li><a href="trabalhe-conosco.html">Trabalhe conosco</a></li><li><a href="contato.html">Contato</a></li></ul>
    </div>
    <div>
      <h4>Área do Cliente</h4>
      <ul><li><a href="portal.html">Portal do Cliente</a></li><li><a href="aplicativo.html">Aplicativo</a></li><li><a href="emissor.html">Emissor de Notas</a></li><li><a {ext(DAS)}>DAS / MEI</a></li></ul>
    </div>
    <div>
      <h4>Fale conosco</h4>
      <ul><li><a href="{TEL_LINK}">{TEL}</a></li><li><a {ext(WA)}>WhatsApp {WA_NUM}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>{ENDERECO}</li><li>{HORARIO}</li></ul>
    </div>
  </div>
  <div class="footer-bottom">
    <span>© 2026 Conttech Contadores Associados. Todos os direitos reservados.</span>
    <nav><a {ext("https://conttechca.com.br/politicadeprivacidade")}>Política de Privacidade</a><a {ext("https://conttechca.com.br/termosdeuso")}>Termos de Uso</a></nav>
  </div>
</div></footer>
<a class="wa-float" {ext(WA)} aria-label="Fale no WhatsApp">{I["wa"]}</a>
<script src="assets/main.js"></script>
</body>
</html>'''

def page_hero(crumb, title, lead=""):
    lead_html = f'<p class="lead">{lead}</p>' if lead else ''
    return f'''
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Início</a><span>/</span><span>{crumb}</span></div>
  <h1 class="rv">{title}</h1>
  {lead_html}
</div></section>'''

def cta():
    return f'''
<section class="cta"><div class="wrap">
  <div class="cta-box rv">
    <div>
      <span class="eyebrow">Fale com a gente</span>
      <h2 style="margin:16px 0 20px">Vamos cuidar da sua <span class="serif">contabilidade</span>?</h2>
      <p class="lead" style="font-size:17px">Converse com a nossa equipe e descubra a melhor solução para a sua empresa.</p>
      <div class="hero-actions" style="margin-top:28px">
        <a class="btn btn-accent" {ext(WA)}>{I["wa"]} Chamar no WhatsApp</a>
        <a class="btn btn-line" href="contato.html">Enviar mensagem</a>
      </div>
    </div>
    <div class="cta-info">
      <div>{I["chat"]}<span><small>WhatsApp (somente mensagens)</small><b>{WA_NUM}</b></span></div>
      <div>{I["tel"]}<span><small>Telefone fixo (ligações)</small><b>{TEL}</b></span></div>
      <div>{I["clock"]}<span><small>Horário de atendimento</small><b>{HORARIO}</b></span></div>
    </div>
  </div>
</div></section>'''

def area_cards(dark=True):
    return f'''
<div class="cards-3">
  <a class="acard feature rv" href="portal.html">
    <span class="ico">{I["user"]}</span>
    <h3>Portal do Cliente</h3>
    <p>Acesse documentos, guias de impostos, folha de pagamento e envie solicitações para a nossa equipe, 24 horas por dia.</p>
    <span class="go">Acessar o portal {I["right"]}</span>
  </a>
  <a class="acard rv" href="aplicativo.html">
    <span class="ico">{I["phone"]}</span>
    <h3>Aplicativo Conttech</h3>
    <p>Tudo o que está no portal, na palma da mão. Disponível para Android e iPhone.</p>
    <span class="go">Baixar o aplicativo {I["right"]}</span>
  </a>
  <a class="acard rv" href="emissor.html">
    <span class="ico">{I["receipt"]}</span>
    <h3>Emissor de Notas</h3>
    <p>Emita suas notas fiscais de forma simples e rápida, direto pelo navegador.</p>
    <span class="go">Emitir nota fiscal {I["right"]}</span>
  </a>
</div>'''

def write(name, title, desc, active, body):
    html = head(title, desc) + header(active) + body + footer()
    (ROOT / name).write_text(html, encoding="utf-8")
    print("ok", name)

# ---------------------------------------------------------------- páginas
def photo_cta():
    return f"""
<section class="pcta"><div class="pcta-box">
  <img src="img/hero.webp" alt="" loading="lazy">
  <div class="pcta-in rv">
    <span class="pill">✦ Fale com a gente</span>
    <h2>Pronto para acelerar o crescimento da sua empresa?</h2>
    <p>Conte com contadores experientes para superar desafios, aproveitar oportunidades e crescer com segurança.</p>
    <a class="pbtn" {ext(WA)}>Agendar uma conversa <span>{I["arrow"]}</span></a>
  </div>
</div></section>"""

def home():
    ticker = "".join(f"<span>{s}</span>" for s in SLOGANS * 2)
    feats = "".join(f'''<div class="feat rv"><div class="num">0{i+1}</div><h3>{t}</h3><p>{d}</p></div>''' for i,(t,d) in enumerate(DIFERENCIAIS))
    svcs = "".join(f'''<a class="svc rv" href="servicos.html#{k}"><span class="n">0{i+1}</span><h3>{t}</h3><p>{d}</p><span class="arr">{I["arrow"]}</span></a>''' for i,(k,t,d) in enumerate(SERVICOS))
    clientes = "".join(f'<a {ext(u)}>{n}</a>' for n,u in CLIENTES)
    body = f'''
<section class="hero"><div class="wrap">
  <span class="eyebrow rv">Escritório de contabilidade em Joinville/SC</span>
  <h1 class="rv">Muito mais que contabilidade. <span class="serif">Soluções completas</span> para a sua empresa.</h1>
  <div class="hero-row">
    <p class="lead rv">Contabilidade consultiva e personalizada para reduzir custos, otimizar processos e fazer o seu negócio crescer com segurança.</p>
    <div class="hero-actions rv">
      <a class="btn btn-accent" {ext(WA)}>Entre em contato {I["right"]}</a>
      <a class="btn btn-line" href="servicos.html">Nossos serviços</a>
    </div>
  </div>
  <div class="hero-media rv">
    <video autoplay muted loop playsinline poster="img/hero.webp"><source src="img/hero.mp4" type="video/mp4"></video>
    <div class="hero-badge"><b>2012</b><span>Desde 2012 ao lado<br>de quem empreende</span></div>
  </div>
</div></section>

<div class="ticker" aria-hidden="true"><div class="ticker-track">{ticker}</div></div>

<section><div class="wrap">
  <div class="sec-head">
    <div><span class="eyebrow">Nossos diferenciais</span><h2>Credibilidade e qualidade em <span class="serif">cada detalhe</span></h2></div>
    <p>Trabalhamos para que você tenha tempo, tranquilidade e números claros para decidir o futuro da sua empresa.</p>
  </div>
  <div class="grid-4">{feats}</div>
</div></section>

<section style="padding-top:0"><div class="wrap split">
  <div class="split-img rv"><img src="img/sobre.webp" alt="Mesa de trabalho com notebook e calculadora" loading="lazy"></div>
  <div class="rv">
    <span class="eyebrow">Sobre nós</span>
    <h2>Uma relação de <span class="serif">confiança</span> construída desde 2012</h2>
    <p>A Conttech Contadores Associados nasceu com o ideal de ser o diferencial do mercado contábil. Ao longo dos anos, construímos uma relação sólida de confiança com clientes e parceiros, oferecendo recursos técnicos, praticidade, transparência, comprometimento e responsabilidade nas informações e soluções.</p>
    <p><b>Missão:</b> realizar um atendimento eficaz, ágil, profissional e ético, para que todo cliente empreendedor prospere em seus negócios.</p>
    <div class="stats"><div><b>2012</b><span>Ano de fundação</span></div><div><b>5</b><span>Áreas de assessoria</span></div><div><b>100%</b><span>Equipe qualificada</span></div></div>
    <a class="btn btn-dark" href="sobre.html">Saiba mais {I["right"]}</a>
  </div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="sec-head">
    <div><span class="eyebrow">Nossos serviços</span><h2>Tudo o que a sua empresa precisa, <span class="serif">em um só lugar</span></h2></div>
    <p>Da abertura ao planejamento tributário, acompanhamos cada etapa com qualidade e proximidade.</p>
  </div>
  <div class="svc-list">{svcs}</div>
</div></section>

<section class="dark"><div class="wrap">
  <div class="sec-head">
    <div><span class="eyebrow">Área do Cliente</span><h2>Sua contabilidade, <span class="serif">online</span> e sempre à mão</h2></div>
    <p>Portal, aplicativo e emissor de notas fiscais para você resolver tudo sem sair da empresa.</p>
  </div>
  {area_cards()}
</div></section>

<section><div class="wrap">
  <div class="sec-head">
    <div><span class="eyebrow">Nossos clientes</span><h2>Empresas que <span class="serif">confiam</span> na Conttech</h2></div>
    <p>Atendemos empresas de diversos portes e segmentos em Joinville e região.</p>
  </div>
  <div class="clients rv">{clientes}</div>
</div></section>
''' + cta()
    write("index.html", "Conttech Contadores Associados | Contabilidade em Joinville/SC",
          "Escritório de contabilidade em Joinville/SC desde 2012. Assessoria contábil, fiscal, trabalhista, legal e abertura de empresas.",
          "home", body)

def sobre():
    body = page_hero("Sobre nós", 'Conheça o escritório <span class="serif">Conttech</span> Contadores Associados',
        "Fundada em 2012, com o ideal de ser o diferencial do mercado contábil.") + f'''
<section><div class="wrap split">
  <div class="split-img rv"><img src="img/sobre.webp" alt="Mesa de trabalho com notebook e calculadora" loading="lazy"></div>
  <div class="rv">
    <span class="eyebrow">Nossa história</span>
    <h2>Desde 2012 ao lado de quem <span class="serif">empreende</span></h2>
    <p>A Conttech Contadores Associados foi fundada em 2012 com o ideal de ser o diferencial do mercado contábil.</p>
    <p>Ao longo dos anos, construímos uma relação sólida de confiança com nossos clientes e parceiros, oferecendo recursos técnicos, praticidade, transparência, comprometimento e responsabilidade nas informações e soluções.</p>
    <div class="bars" style="margin-top:34px">
      <div class="bar"><label>Equipe Qualificada <span>100%</span></label><div class="t"><i></i></div></div>
      <div class="bar"><label>Disponibilidade <span>100%</span></label><div class="t"><i></i></div></div>
      <div class="bar"><label>Organização <span>100%</span></label><div class="t"><i></i></div></div>
      <div class="bar"><label>Iniciativa <span>100%</span></label><div class="t"><i></i></div></div>
    </div>
  </div>
</div></section>
<section style="padding-top:0"><div class="wrap">
  <div class="mvv">
    <div class="mvv-card rv"><span class="tag">Visão</span><p>Ser referência em Joinville e Região como uma empresa prestadora de serviços contábeis atual, tecnológica e comprometida com seus valores.</p></div>
    <div class="mvv-card rv"><span class="tag">Missão</span><p>Realizar um atendimento eficaz, ágil, profissional e ético, para que todo cliente empreendedor, de qualquer porte e ramo de atividade, prospere em seus negócios, à luz da legislação vigente e da responsabilidade social.</p></div>
    <div class="mvv-card rv"><span class="tag">Valores</span><div class="chips"><span>Ética</span><span>Transparência</span><span>Eficiência</span><span>Agilidade</span><span>Responsabilidade</span><span>Comprometimento</span></div></div>
  </div>
</div></section>''' + cta()
    write("sobre.html", "Sobre nós | Conttech Contadores Associados",
          "Conheça a Conttech Contadores Associados: história, visão, missão e valores.", "sobre", body)

def servicos():
    cards = ""
    for i,(k,t,d) in enumerate(SERVICOS):
        wide = " wide" if i == 4 else ""
        if wide:
            cards += f'''<div class="svc-card wide rv" id="{k}"><div><span class="n">0{i+1}</span><h3 style="margin-top:12px">{t}</h3></div><div><p>{d}</p><a class="btn btn-dark" style="margin-top:22px" {ext(WA)}>Quero abrir minha empresa {I["right"]}</a></div></div>'''
        else:
            cards += f'''<div class="svc-card rv" id="{k}"><span class="n">0{i+1}</span><h3>{t}</h3><p>{d}</p></div>'''
    body = page_hero("Serviços", 'Assessoria completa para <span class="serif">cada etapa</span> da sua empresa',
        "Contabilidade, fiscal, trabalhista, legal e societário com atendimento próximo e consultivo.") + f'''
<section><div class="wrap"><div class="svc-cards">{cards}</div></div></section>''' + cta()
    write("servicos.html", "Serviços | Conttech Contadores Associados",
          "Assessoria contábil, trabalhista, legal, fiscal e abertura de empresas em Joinville/SC.", "servicos", body)

def links():
    nav = "".join(f'<a href="#{k}">{t}</a>' for k,t,_ in LINKS)
    groups = ""
    for k,t,items in LINKS:
        ls = "".join(f'<a {ext(u)}><span>{n}</span>{I["arrow"]}</a>' for n,u in items)
        groups += f'<div class="lgroup rv" id="{k}"><h2>{t} <small>{len(items)} links</small></h2><div class="lgrid">{ls}</div></div>'
    body = page_hero("Links úteis", 'Links <span class="serif">úteis</span>',
        "Os principais portais contábeis, tributários, financeiros, jurídicos e bancários reunidos em um só lugar.") + f'''
<section><div class="wrap links-layout">
  <nav class="links-nav">{nav}</nav>
  <div>{groups}</div>
</div></section>'''
    write("links.html", "Links úteis | Conttech Contadores Associados",
          "Links contábeis, tributários, financeiros, jurídicos e bancários.", "links", body)

def trabalhe():
    areas = ["Fiscal","Contabilidade","Departamento Pessoal","Societário","Marketing","Financeiro","Administrativo","Consultoria","TI"]
    opts = "".join(f"<option>{a}</option>" for a in areas)
    body = page_hero("Trabalhe conosco", 'Venha fazer parte da <span class="serif">nossa equipe</span>',
        "Cadastre seu currículo e participe de futuros processos de seleção.") + f'''
<section><div class="wrap form-wrap">
  <div class="rv">
    <span class="eyebrow">Carreira</span>
    <h2 style="margin:16px 0 20px">Crescer junto com a <span class="serif">Conttech</span></h2>
    <p class="lead" style="font-size:17px">Buscamos pessoas comprometidas, organizadas e com iniciativa. Escolha a área de interesse e envie seu currículo em PDF.</p>
    <div class="chips" style="margin-top:26px">{"".join(f"<span>{a}</span>" for a in areas)}</div>
  </div>
  <form class="form rv" id="form-curriculo" data-kind="curriculo">
    <div class="row-2">
      <div class="field"><label for="c-nome">Nome completo</label><input id="c-nome" name="nome" required></div>
      <div class="field"><label for="c-tel">Telefone</label><input id="c-tel" name="telefone" type="tel" required></div>
    </div>
    <div class="field"><label for="c-email">E-mail</label><input id="c-email" name="email" type="email" required></div>
    <div class="field"><label for="c-area">Selecione uma área</label><select id="c-area" name="area" required><option value="">Selecione…</option>{opts}</select></div>
    <div class="field"><label for="c-cv">Currículo (somente arquivos PDF)</label><input id="c-cv" name="curriculo" type="file" accept="application/pdf"></div>
    <label class="check"><input type="checkbox" class="consent"> Autorizo a Conttech a armazenar meus dados para processos de seleção, conforme a Política de Privacidade.</label>
    <button class="btn btn-accent" type="submit" disabled>Enviar {I["right"]}</button>
    <p class="form-note">Ao enviar, abriremos seu e-mail com a mensagem pronta para <b>{EMAIL}</b>. Lembre de anexar o PDF do currículo.</p>
  </form>
</div></section>'''
    write("trabalhe-conosco.html", "Trabalhe conosco | Conttech Contadores Associados",
          "Cadastre seu currículo e participe dos processos de seleção da Conttech.", "trabalhe", body)

def contato():
    body = page_hero("Contato", 'Fale <span class="serif">conosco</span>',
        "Preencha os campos abaixo, seu contato é importante.") + f'''
<section><div class="wrap form-wrap">
  <div class="rv">
    <div class="info-list">
      <div class="info-item"><span class="ico">{I["pin"]}</span><span><small>Endereço</small><b>{ENDERECO}</b></span></div>
      <a class="info-item" href="{TEL_LINK}"><span class="ico">{I["tel"]}</span><span><small>Telefone (ligações)</small><b>{TEL}</b></span></a>
      <a class="info-item" {ext(WA)}><span class="ico">{I["chat"]}</span><span><small>WhatsApp (somente mensagens)</small><b>{WA_NUM}</b></span></a>
      <a class="info-item" href="mailto:{EMAIL}"><span class="ico">{I["mail"]}</span><span><small>E-mail</small><b>{EMAIL}</b></span></a>
      <div class="info-item"><span class="ico">{I["clock"]}</span><span><small>Horário de funcionamento</small><b>Segunda a sexta, das 08:00 às 12:00 e das 13:30 às 18:00</b></span></div>
    </div>
    <div class="map"><iframe loading="lazy" title="Mapa Conttech" src="https://maps.google.com/maps?q=Rua%20Urussanga%2C%201217%2C%20Bucarein%2C%20Joinville%20SC&z=16&output=embed"></iframe></div>
  </div>
  <form class="form rv" id="form-contato" data-kind="contato">
    <div class="row-2">
      <div class="field"><label for="f-nome">Nome</label><input id="f-nome" name="nome" required></div>
      <div class="field"><label for="f-tel">Telefone</label><input id="f-tel" name="telefone" type="tel"></div>
    </div>
    <div class="field"><label for="f-email">E-mail</label><input id="f-email" name="email" type="email" required></div>
    <div class="field"><label for="f-assunto">Assunto</label><input id="f-assunto" name="assunto"></div>
    <div class="field"><label for="f-msg">Mensagem</label><textarea id="f-msg" name="mensagem" required></textarea></div>
    <label class="check"><input type="checkbox" class="consent"> Autorizo a Conttech a utilizar meus dados para retornar este contato, conforme a Política de Privacidade.</label>
    <button class="btn btn-accent" type="submit" disabled>Enviar mensagem {I["right"]}</button>
    <p class="form-note">Prefere conversar agora? <a {ext(WA)} style="color:var(--accent);font-weight:700">Chame no WhatsApp</a>.</p>
  </form>
</div></section>'''
    write("contato.html", "Contato | Conttech Contadores Associados",
          "Endereço, telefone, WhatsApp, e-mail e horário de atendimento da Conttech em Joinville/SC.", "contato", body)

def tool_page(fname, key, crumb, title, lead, panel, perks, extra=""):
    perks_html = "".join(f'<div class="perk rv"><span class="ico">{I[ic]}</span><h3>{t}</h3><p>{d}</p></div>' for ic,t,d in perks)
    body = f'''
<section class="page-hero"><div class="wrap tool-hero">
  <div>
    <div class="crumbs"><a href="index.html">Início</a><span>/</span><span>Área do Cliente</span><span>/</span><span>{crumb}</span></div>
    <h1 class="rv">{title}</h1>
    <p class="lead rv">{lead}</p>
    {extra}
  </div>
  <div class="rv">{panel}</div>
</div></section>
<section><div class="wrap"><div class="perks">{perks_html}</div></div></section>
<section class="dark"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">Área do Cliente</span><h2>Outros <span class="serif">acessos</span></h2></div><p>Tudo o que você precisa para acompanhar a sua empresa.</p></div>
  {area_cards()}
</div></section>'''
    write(fname, f"{crumb} | Conttech Contadores Associados", lead, key, body)

def portal():
    panel = f'''<div class="tool-panel">
  <span class="eyebrow">Como acessar</span>
  <ol class="steps" style="margin-top:18px">
    <li><span><b>Clique em “Entrar no portal”</b><span>Você será levado ao portal Acessórias da Conttech.</span></span></li>
    <li><span><b>Informe seu login e senha</b><span>Os dados de acesso são enviados pela nossa equipe.</span></span></li>
    <li><span><b>Pronto</b><span>Consulte documentos, guias e envie solicitações.</span></span></li>
  </ol>
</div>'''
    extra = f'''<div class="hero-actions rv" style="margin-top:32px"><a class="btn btn-accent" {ext(PORTAL)}>Entrar no portal {I["arrow"]}</a><a class="btn btn-line" {ext(WA)}>Pedir meu acesso</a></div>
<a class="subtle-link" {ext(PORTAL_ANTIGO)}>Precisa do portal antigo (Contábil Data)? Acesse aqui {I["arrow"]}</a>'''
    tool_page("portal.html", "portal", "Portal do Cliente",
        'Portal do <span class="serif">Cliente</span>',
        "Acesse o portal Conttech para consultar documentos, guias de impostos, folha de pagamento e falar com a nossa equipe, a qualquer hora.",
        panel,
        [("folder","Documentos organizados","Balancetes, guias, holerites e obrigações da sua empresa, organizados em um só lugar."),
         ("bell","Avisos de vencimento","Receba as guias e os lembretes de prazos para não perder nenhum pagamento."),
         ("chat","Solicitações online","Abra pedidos e acompanhe o atendimento com a nossa equipe pelo portal.")], extra)

def aplicativo():
    panel = f'''<div class="phone"><div class="phone-in">
  <img src="img/logo-white.png" alt="">
  <div>Documentos <i>12 novos</i></div><div>Guias de impostos <i>Vence dia 20</i></div><div>Folha de pagamento <i>Disponível</i></div><div>Solicitações <i>Abrir</i></div>
</div></div>'''
    extra = f'''<div class="store-btns rv">
  <a class="store" {ext(PLAY)}>{I["android"]}<span><small>Disponível no</small><b>Google Play</b></span></a>
  <a class="store" {ext(APPLE)}>{I["apple"]}<span><small>Baixar na</small><b>App Store</b></span></a>
</div>'''
    tool_page("aplicativo.html", "app", "Aplicativo",
        'O aplicativo da <span class="serif">Conttech</span> no seu celular',
        "Baixe o app Conttech Contadores Associados e acompanhe documentos, guias e solicitações direto do celular, no Android ou no iPhone.",
        panel,
        [("zap","Acesso rápido","Entre com o mesmo login do portal e encontre tudo em poucos toques."),
         ("bell","Notificações","Seja avisado quando novos documentos e guias estiverem disponíveis."),
         ("shield","Seguro","Seus dados protegidos, com acesso exclusivo para a sua empresa.")], extra)

def emissor():
    panel = f'''<div class="tool-panel">
  <span class="eyebrow">Emissão em 3 passos</span>
  <ol class="steps" style="margin-top:18px">
    <li><span><b>Entre no emissor</b><span>Faça login com o usuário fornecido pela Conttech.</span></span></li>
    <li><span><b>Preencha os dados da nota</b><span>Tomador, serviço ou produto e valores.</span></span></li>
    <li><span><b>Emita e envie</b><span>A nota fica salva e pronta para enviar ao seu cliente.</span></span></li>
  </ol>
</div>'''
    extra = f'''<div class="hero-actions rv" style="margin-top:32px"><a class="btn btn-accent" {ext(EMISSOR)}>Acessar o emissor {I["arrow"]}</a><a class="btn btn-line" {ext(WA)}>Preciso de ajuda</a></div>'''
    tool_page("emissor.html", "emissor", "Emissor de Notas",
        'Emissor de <span class="serif">Notas Fiscais</span>',
        "Emita as notas fiscais da sua empresa de forma simples e rápida, direto pelo navegador, com o suporte da equipe Conttech.",
        panel,
        [("receipt","Notas em minutos","Emissão simples, sem precisar instalar nenhum programa."),
         ("cloud","Tudo na nuvem","Histórico de notas salvo e disponível sempre que precisar."),
         ("chat","Suporte da Conttech","Dúvidas na emissão? Nossa equipe ajuda pelo WhatsApp.")], extra)


FAQ = [
 ("Como acesso o Portal do Cliente?", "Clique em “Portal do Cliente” no topo do site e entre com o login e a senha enviados pela nossa equipe. Se ainda não tem acesso, chame a gente no WhatsApp."),
 ("O aplicativo é diferente do portal?", "Não. O aplicativo Conttech Contadores Associados traz as mesmas informações do portal, no celular. Está disponível no Google Play e na App Store."),
 ("Vocês ajudam a abrir a minha empresa?", "Sim. Fazemos a abertura, a alteração contratual e o fechamento de empresas, com a indicação do melhor enquadramento tributário."),
 ("Como emito minhas notas fiscais?", "Pelo Emissor de Notas da Conttech, direto no navegador, com o usuário fornecido pela nossa equipe."),
]

def home():
    bento = ""
    for i,(k,t,d) in enumerate(SERVICOS):
        cls = "bx big" if i==0 else ("bx wide" if i==4 else ("bx span2" if i==3 else "bx"))
        bento += f'<a class="{cls} rv" href="servicos.html#{k}"><span class="n">0{i+1}</span><h3>{t}</h3><p>{d}</p><span class="go">Saiba mais {I["right"]}</span></a>'
    steps = "".join(f'<div class="stp rv"><span class="n">0{i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(DIFERENCIAIS))
    clientes = "".join(f'<a {ext(u)}>{n}</a>' for n,u in CLIENTES)
    faq = "".join(f'<details class="qa rv"><summary>{q}<span class="pm"></span></summary><p>{a}</p></details>' for q,a in FAQ)
    body = f"""
<section class="hx"><div class="wrap hx-grid">
  <div class="hx-text">
    <span class="eyebrow rv">Contabilidade consultiva em Joinville/SC</span>
    <h1 class="rv">Muito mais que contabilidade. <span class="serif">Soluções completas</span> para a sua empresa.</h1>
    <p class="lead rv">Contabilidade personalizada para reduzir custos, otimizar processos e fazer o seu negócio crescer com segurança.</p>
    <div class="hero-actions rv"><a class="btn btn-accent" {ext(WA)}>Entre em contato {I["right"]}</a><a class="btn btn-line" href="servicos.html">Nossos serviços</a></div>
    <div class="hx-mini rv"><div><b>2012</b><span>Desde</span></div><div><b>5</b><span>Áreas de assessoria</span></div><div><b>{len(CLIENTES)}+</b><span>Empresas parceiras</span></div></div>
  </div>
  <div class="hx-media rv">
    <video autoplay muted loop playsinline poster="img/hero.webp"><source src="img/hero.mp4" type="video/mp4"></video>
    <div class="hx-float f1"><span class="ico">{I["shield"]}</span><span><b>100%</b><small>Equipe qualificada</small></span></div>
    <a class="hx-float f2" href="portal.html"><span class="ico">{I["user"]}</span><span><b>Portal do Cliente</b><small>Acesse 24h por dia</small></span></a>
  </div>
</div></section>

<section class="quick"><div class="wrap quick-grid">
  <a class="q rv" href="portal.html"><span class="ico">{I["user"]}</span><span><b>Portal do Cliente</b><small>Documentos e guias</small></span>{I["arrow"]}</a>
  <a class="q rv" href="aplicativo.html"><span class="ico">{I["phone"]}</span><span><b>Aplicativo</b><small>Android e iPhone</small></span>{I["arrow"]}</a>
  <a class="q rv" href="emissor.html"><span class="ico">{I["receipt"]}</span><span><b>Emissor de Notas</b><small>Emita sua nota fiscal</small></span>{I["arrow"]}</a>
  <a class="q rv" {ext(DAS)}><span class="ico">{I["doc"]}</span><span><b>DAS / MEI</b><small>Guia do MEI na Receita</small></span>{I["arrow"]}</a>
</div></section>

<section><div class="wrap">
  <div class="center-head"><span class="eyebrow">Nossos serviços</span><h2>Tudo o que a sua empresa precisa, <span class="serif">em um só lugar</span></h2></div>
  <div class="bento">{bento}</div>
</div></section>

<section class="navy"><div class="wrap">
  <div class="center-head light"><span class="eyebrow">Nossos diferenciais</span><h2>Como a Conttech faz a diferença no seu dia a dia</h2></div>
  <div class="stps">{steps}</div>
</div></section>

<section><div class="wrap ab">
  <div class="ab-imgs rv">
    <img class="i1" src="img/sobre.webp" alt="Mesa de trabalho com notebook e calculadora" loading="lazy">
    <img class="i2" src="img/hero.webp" alt="Equipe no escritório" loading="lazy">
    <div class="ab-tag"><b>2012</b><span>Ano de fundação</span></div>
  </div>
  <div class="rv">
    <span class="eyebrow">Sobre nós</span>
    <h2 style="margin:18px 0 20px">Uma relação de <span class="serif">confiança</span> construída ano após ano</h2>
    <p style="color:var(--ink-2);margin-bottom:16px">A Conttech Contadores Associados nasceu com o ideal de ser o diferencial do mercado contábil, oferecendo recursos técnicos, praticidade, transparência, comprometimento e responsabilidade nas informações e soluções.</p>
    <div class="mv">
      <div><b>Missão</b><p>Atendimento eficaz, ágil, profissional e ético, para que todo cliente empreendedor prospere em seus negócios.</p></div>
      <div><b>Visão</b><p>Ser referência em Joinville e Região como empresa contábil atual, tecnológica e comprometida com seus valores.</p></div>
    </div>
    <a class="btn btn-dark" href="sobre.html">Conheça a Conttech {I["right"]}</a>
  </div>
</div></section>


<section id="socios"><div class="wrap">
  <div class="center-head"><span class="eyebrow">Quem está por trás da Conttech</span><h2>Os sócios que cuidam da <span class="serif">sua empresa</span></h2><p style="margin-top:14px;color:var(--ink-2)">Contadores que acompanham de perto cada cliente, com experiência, ética e compromisso com resultados.</p></div>
  <div class="team">
    <div class="tm rv"><div class="tm-wrap"><div class="tm-ph"><img src="img/socio-1.webp" alt="Sócio da Conttech" loading="lazy" onerror="this.style.display='none'"><span class="ini">S1</span></div><a class="tm-btn" {ext(WA)} aria-label="Falar com o sócio">{I["arrow"]}</a></div><p><b>Nome do Sócio</b> <span>– Sócio-fundador · Contador</span></p></div>
    <div class="tm rv"><div class="tm-wrap"><div class="tm-ph"><img src="img/socio-2.webp" alt="Sócio da Conttech" loading="lazy" onerror="this.style.display='none'"><span class="ini">S2</span></div><a class="tm-btn" {ext(WA)} aria-label="Falar com o sócio">{I["arrow"]}</a></div><p><b>Nome do Sócio</b> <span>– Sócio · Contador</span></p></div>
  </div>
</div></section>
<section class="soft"><div class="wrap">
  <div class="center-head"><span class="eyebrow">Nossos clientes</span><h2>Empresas que confiam na Conttech</h2></div>
  <div class="clients center rv">{clientes}</div>
</div></section>

<section><div class="wrap faq-c">
  <div class="center-head"><span class="eyebrow">Dúvidas frequentes</span><h2>Perguntas que nossos clientes fazem</h2></div>
  <div class="faq">{faq}</div>
</div></section>
""" + photo_cta()
    write("index.html", "Conttech Contadores Associados | Contabilidade em Joinville/SC",
          "Escritório de contabilidade em Joinville/SC desde 2012.", "home", body)

if __name__ == "__main__":
    home(); sobre(); servicos(); links(); trabalhe(); contato(); portal(); aplicativo(); emissor()
