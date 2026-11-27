import csv, json
from pathlib import Path
from xml.sax.saxutils import escape
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import BarChart, Reference
from openpyxl.comments import Comment
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Flowable
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

base=Path(__file__).resolve().parent
data=base.parent
alt=list(csv.DictReader((base/'alternativas.csv').open()))
catalog=list(csv.DictReader((data/'catalog-2pcs.csv').open()))
paths=[
('PCBWay | orçamento','https://www.pcbway.com/orderonline.aspx'),
('PCBWay | montagem','https://www.pcbway.com/pcb-assembly.html'),
('JLCPCB | taxas','https://jlcpcb.com/help/article/pcb-assembly-price'),
('JLCPCB | catálogo','https://jlcpcb.com/parts'),
('JLCPCB | frete','https://jlcpcb.com/shipping'),
('JLCPCB | capacidade PCBA','https://jlcpcb.com/capabilities/pcb-assembly-capabilities'),
('JLCPCB | sourcing','https://jlcpcb.com/help/article/pcba-parts-sourcing-instruction'),
('JLCPCB | consignação','https://jlcpcb.com/help/article/consignment-part-terms-conditions'),
('Cupons JLCPCB | política atual','https://jlcpcb.com/help/article/how-do-i-use-a-coupon-for-my-order'),
('Cupons JLCPCB | detalhamento do pacote','https://jlcpcb.com/fr/help/article/new-customer-coupons'),
('JLCPCB | patrocínio','https://jlcpcb.com/cooperation'),
('PCBWay | patrocínio','https://www.pcbway.com/sponsor.html'),
('PCBWay | primeira conta / indicação','https://www.pcbway.com/helpcenter/promotions/How_does_the_referral_program_work_.html'),
('PCBWay | projetos compartilhados','https://www.pcbway.com/blog/help_center/How_to_Share_Projects_in_PCBWay_Community_d27959dc.html'),
('JLCPCB | suporte','https://jlcpcb.com/help/article/how-do-i-get-support'),
('PCBWay | contato para orçamento','https://www.pcbway.com/helpcenter/Findproducts/How_do_I_place_an_order_.html'),
('Vertex PCB | montagem e prototipagem','https://www.vertexpcb.com/montagem-e-prototipagem'),
('MGS Eletrônica | montagem de placas','https://mgs.ind.br/produtos/montagem-de-placas-eletronicas/'),
('LIPS Maker | parcerias e prototipagem','https://lipsmaker.com.br/contato/'),
('TI | LM5164DDAT','https://www.ti.com/product/LM5164/part-details/LM5164DDAT'),
('TI | SN74LVC2G74','https://www.ti.com/lit/ds/symlink/sn74lvc2g74.pdf'),
('Receita Federal | impostos da remessa','https://www.gov.br/receitafederal/pt-br/assuntos/aduana-e-comercio-exterior/manuais/remessas-postal-e-expressa/preciso-pagar-impostos-nas-compras-internacionais/quais-sao-os-impostos-devidos'),
 ('JLCPCB | Black Friday 2026','https://jlcpcb.com/events/black-friday-2026'),
('PCBWay | regras da montagem de US$ 29','https://www.pcbway.com/blog/PCB_Assembly/How_to_Get_29_PCB_Assembly_and_Meet_the_Requirements_e334dbde.html'),
('PCBWay | concurso KiCad 2026','https://www.pcbway.com/activity/2026-kicad-pcb-design-contest.html'),
]
promo=[
('JLCPCB • Black Friday 2026','Campanha oficial de 18/11 a 02/12 (ET). Valor máximo divulgado agrega serviços; disponibilidade e regras variam.','Resgatar o cupom PCBA disponível e comparar com primeira compra. Não antecipar fabricação por prazo de cupom.','23'),
('PCBWay • montagem US$ 29','Oferta exige até 200 componentes por placa e 100 tipos. A PS28 tem 207 SMT e 235 posições com THT.','Excluir do orçamento desta revisão. A oferta também limita as juntas THT a 100 por pedido; duas placas têm 126.','24'),
('JLCPCB • primeira compra','Pacote anunciado de US$ 70 repartido. O guia lista US$ 10 de PCBA, US$ 6 de PCB e US$ 10 de frete acima de US$ 15. Outros créditos são para outros serviços.','Simular um cupom elegível por pedido, considerando frete duplicado se dividir. Confirmar oferta no Coupon Center para o destino e pagamento.','9, 10'),
('JLCPCB • cupons SMT','O guia lista cupons mensais de US$ 9, US$ 9 e US$ 6.','Cenário base sem cupom. Comparar o desconto disponível no checkout com o de primeira compra.','9, 10'),
('JLCPCB • educação','Patrocínio de PCB para projetos estudantis por JLCPCB/EasyEDA, sujeito à análise.','Só se houver vínculo e projeto elegível. Perguntar especificamente sobre montagem, peças, frete, KiCad e contrapartida.','11'),
('JLCPCB • divulgação','Programa de creators/embaixadores com cupons ou recompensa sujeitos à seleção.','Usar se a divulgação de recuperação de hardware já fizer sentido e a contrapartida couber no cronograma.','11'),
('PCBWay • indicação','A página oficial menciona US$ 5 ao novo indicado.','Confirmar categoria e validade. Simular US$ 5 somente após aparecer na conta.','13'),
('PCBWay • projetos e estudantes','Programa educativo e Cool Projects aceitam propostas; estudantes podem precisar comprovar vínculo e apresentar resultados.','Enviar resumo próprio do PS28, orçamento e pedido explícito de crédito PCBA + frete, via sponsor@pcbway.com.','12'),
('PCBWay • hardware aberto','Compartilhamento pode gerar crédito e comissão de pedidos de terceiros.','Sem receita na projeção. Publicar só material autoral licenciado, com consentimento e após revisão de segurança.','14'),
]
contacts=[
('PCBWay • service@pcbway.com','Cotação turnkey para fabricar 5 e montar 2 nas duas faces com 207 SMT + 28 THT. Pedir 1 e 2 unidades montadas como opções e custo de componentes, MOQ e inspeção.','16'),
('JLCPCB • support@jlcpcb.com','Pedir preço completo Standard, 5 PCBs/2 montadas, 1,6 mm, ENIG, 1 oz externo e 0,5 oz interno. Pedir rota de Global Sourcing/THT e cupom aplicável.','15'),
('PCBWay • sponsor@pcbway.com','Candidatar o projeto de recuperação como Cool Project. Incluir etapa de engenharia, durabilidade e reaproveitamento. Perguntar se o crédito cobre PCBA e frete.','12'),
('Vertex PCB • WhatsApp (31) 99931-7882','Pedir preço para uma ou duas placas, SMT duas faces, THT, revisão de solda e chicote START pronto. Confirmar MOQ e origem das peças.','17'),
('MGS Eletrônica • formulário','Pedir preço de montagem SMD/PTH de protótipo e perguntar se aceitam pequenas quantidades e sourcing completo.','18'),
('LIPS Maker / UFMG • formulário','Consultar parceria de prototipagem, inspeção e acesso a bancada. Solicitar indicação de montador; confirmar serviço e custo.','19'),
]
wb=Workbook()
s=wb.active;s.title='Orçamento'
for row in [
('PS28 • Lote de referência','USD','Ajustes e premissas'),
('PCBs fabricadas',5,'Lote de referência PCBWay; cotar 1 e 2 montadas'),
('PCBs montadas',2,'Preferência por montagem completa'),
('Câmbio efetivo BRL/USD',None,'Inserir valor com encargos do meio de pagamento'),
('PCBWay - fabricação',114.47,'Cinco PCBs; 1 oz interno; calculadora PCBWay'),
('PCBWay - SMT',88.5,'Duas unidades; ambas as faces; mão de obra'),
('PCBWay - SMT + THT',96.87,'Duas unidades; mão de obra'),
('PCBWay - FedEx FICP',50.76,'Brasil; confirmar CEP no checkout'),
('PCBWay - componentes/itens externos',None,'Pedir valores turnkey na proposta'),
('PCBWay - tributos/desembaraço',None,'Não estimado; inserir valor da proposta/operador'),
('PCBWay - desconto confirmado',0,'Sem cupom confirmado'),
('PCBWay - subtotal apenas SMT','=SUM(B5:B6)+B8','Componentes de fora'),
('PCBWay - subtotal SMT + THT','=B5+B7+B8','Componentes de fora'),
('PCBWay - total antes de tributos','=IF(ISNUMBER(B9),SUM(B13,B9)-B11,"")','Preencha preço real das peças'),
('PCBWay - custo entregue (BRL)','=IF(AND(ISNUMBER(B4),ISNUMBER(B9),ISNUMBER(B10)),(B14+B10)*B4,"")','Preencha câmbio, peças e tributos'),
('JLCPCB - PCB ENIG',None,'Preço indisponível sem sessão; preencher proposta'),
('JLCPCB - setup Standard',51.12,'Tabela, duas faces'),
('JLCPCB - stencil',16.42,'Tabela, duas faces'),
('JLCPCB - juntas SMT por unidade',592,'Contagem de pads SMD numerados'),
('JLCPCB - juntas THT por unidade',63,'Contagem de pads PTH nas 28 posições de compra'),
('JLCPCB - taxa por junta SMT',0.0016,'Até 50.000 juntas'),
('JLCPCB - taxa por junta manual',0.0164,'Estimativa caso THT manual'),
('JLCPCB - taxa manual por ordem',3.58,'Condicional ao processo THT manual'),
('JLCPCB - alimentadores cenário',89,'Hipótese uma cobrança por código SMT, ajustar com carrinho'),
('JLCPCB - taxa por alimentador',1.53,'Standard; Basic/Extended faturados'),
('JLCPCB - subtotal montagem','=SUM(B17:B18)+B3*(B19*B21+B20*B22)+B23+B24*B25','Exclui fixture, inspeção e outros complementos'),
('JLCPCB - peças SMT em estoque',159.7293,'68/89 MPNs; cotação de catálogo no lote de duas'),
('JLCPCB - peças THT em estoque',6.784,'7/20 MPNs; referência de catálogo no lote de duas'),
('JLCPCB - FedEx para Brasil',36.72,'Calculadora 0,3–0,5 kg; faixa indicativa'),
('JLCPCB - peças faltantes e adicionais',None,'Preencher diferenças até o orçamento completo, além da PCB em B16'),
('JLCPCB - desconto confirmado',0,'Sem cupom confirmado'),
('JLCPCB - subtotal parcial','=SUM(B26:B29)','Simulação combinando valores parciais e taxas; sem PCB'),
('JLCPCB - antes de tributos','=IF(AND(ISNUMBER(B16),ISNUMBER(B30)),SUM(B32,B16,B30)-B31,"")','Preencha PCB e faltas'),
('JLCPCB - tributos/desembaraço',None,'Inserir preço do operador em USD equivalente'),
('JLCPCB - custo entregue (BRL)','=IF(AND(ISNUMBER(B4),ISNUMBER(B16),ISNUMBER(B30),ISNUMBER(B34)),(B33+B34)*B4,"")','Preencha câmbio, PCB, faltas e tributos'),
('JLCPCB - fixture opcional',16.42,'Tabela Standard rígido 1–29; se cobrado, somar ao complemento; confira demais custos'),
]:s.append(row)
for key in ('A4','A9','A10','A11','A16','A24','A30','A31','A34'):s[key].comment=Comment('Entrada editável. Confirme o valor no orçamento ou checkout.','PS28')
for n,rows in [('BOM JLCPCB',catalog),('Alternativas',alt)]:
 sh=wb.create_sheet(n); sh.append(list(rows[0]))
 for r in rows:
  sh.append([float(v) if (k in {'Qty','Front','Back','Manual','Stock','QuoteQty','PriceUSD','TotalUSD','Estoque','USD inicial'} and v!='') else v for k,v in r.items()])
 sh.auto_filter.ref=sh.dimensions
for title,heads,rows in [('Cupons',('Programa','Benefício publicado','Ação e condição','Fontes'),promo),
 ('Contatos',('Canal','Pedido','Fonte'),contacts),('Fontes',('Ref.','Documento','URL'),[(i,*p) for i,p in enumerate(paths,1)])]:
 sh=wb.create_sheet(title);sh.append(heads)
 for row in rows:sh.append(row)
comp=wb.create_sheet('Comparativo')
for row in [('PCBWay','PCB','Montagem','Frete'),('SMT','=Orçamento!B5','=Orçamento!B6','=Orçamento!B8'),('SMT + THT','=Orçamento!B5','=Orçamento!B7','=Orçamento!B8')]:comp.append(row)
chart=BarChart();chart.type='bar';chart.grouping='stacked';chart.overlap=100
chart.title='PCBWay • subtotal de serviços (USD)';chart.add_data(Reference(comp,min_col=2,max_col=4,min_row=1,max_row=3),titles_from_data=True);chart.set_categories(Reference(comp,min_col=1,min_row=2,max_row=3));comp.add_chart(chart,'A6')
for sh in wb:
 sh.freeze_panes='B2';sh.sheet_view.showGridLines=False
 for row in sh:
  for c in row:
   c.font=Font(name='Arial',size=10,bold=c.row==1,color='FFFFFF' if c.row==1 else ('005C82' if c.data_type=='f' else '152B3A'))
   if c.row==1:c.fill=PatternFill('solid',fgColor='153B56')
   elif c.row%2==0:c.fill=PatternFill('solid',fgColor='EAF3F6')
   c.alignment=Alignment(vertical='center',wrap_text=sh.title not in ('BOM JLCPCB','Fontes'))
   if isinstance(c.value,str) and c.value.startswith('https://'):c.hyperlink=c.value
 for column in sh.columns:
  maximum=max((len(str(c.value or '')) for c in column if c.data_type!='f'),default=12)
  sh.column_dimensions[column[0].column_letter].width=max(13,min(68,maximum+3))
 if sh.title in ('Orçamento','Cupons','Contatos','Alternativas'):
  for i in range(2,sh.max_row+1):sh.row_dimensions[i].height=42 if sh.title!='Orçamento' else 31
for n in range(4,37):
 if n not in (19,20,24):s.cell(n,2).number_format='#,##0.00;[Red](#,##0.00);0.00' if n not in (21,22,27,28) else '0.0000'
for n in (4,9,10,11,16,24,30,31,34):s.cell(n,2).fill=PatternFill('solid',fgColor='FFF0BA')
wb.save(base/'PS28-cotacao-e-BOM.xlsx')

navy=colors.HexColor('#153B56')
teal=colors.HexColor('#00817C')
sky=colors.HexColor('#8DBBCF')
pale=colors.HexColor('#EAF3F6')
ink=colors.HexColor('#172F42')
for name,file in [('DV','DejaVuSans.ttf'),('DVB','DejaVuSans-Bold.ttf')]:
 pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/TTF/'+file))
pdfmetrics.registerFontFamily('DV',normal='DV',bold='DVB',italic='DV',boldItalic='DVB')
style={}
for name,size,lead,color,font in [('Title',32,37,navy,'DVB'),('H',22,26,navy,'DVB'),('Sub',12.5,16,teal,'DVB'),('Body',9.8,15,ink,'DV'),('Small',8.4,12,ink,'DV'),('TH',8.5,11,colors.white,'DVB'),('TD',8.2,11,ink,'DV')]:
 style[name]=ParagraphStyle(name,fontName=font,fontSize=size,leading=lead,textColor=color,spaceAfter=7 if name in ('Body','Sub') else 3)
story=[]
def p(t,k='Body'):story.append(Paragraph(t,style[k]))
def tab(headers,rows,widths):
 parsed=[[Paragraph(escape(str(v)),style['TH' if i==0 else 'TD']) for v in row] for i,row in enumerate([headers,*rows])]
 t=Table(parsed,colWidths=widths,hAlign='LEFT',repeatRows=1)
 t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),navy),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,pale]),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
 story.extend([t,Spacer(1,11)])
def section(title):
 if story:story.append(PageBreak())
 p(title,'H');story.append(Spacer(1,9))
def src(*nums):
 p('Fontes · '+' · '.join(f'<link href="{paths[i-1][1]}" color="#006A73">{escape(paths[i-1][0])}</link>' for i in nums),'Small')
class Bars(Flowable):
 def __init__(self,data,maxval):super().__init__();self.rows=data;self.limit=maxval;self.width=485;self.height=45*len(data)+14
 def draw(self):
  c=self.canv
  for i,(label,parts,amount) in enumerate(self.rows):
   y=self.height-24-i*45;c.setFont('DVB',9);c.setFillColor(navy);c.drawString(0,y+9,label);c.drawRightString(485,y+9,amount)
   x=0
   for j,val in enumerate(parts):
    w=485*val/self.limit;c.setFillColor((navy,teal,sky)[j]);c.rect(x,y-8,w,11,fill=1,stroke=0);x+=w

p('PS28','Title')
p('Relatório de compra e montagem', 'H')
p('26 NOV 2026  ·  PCB 3a3d7a5fdf4e  ·  BRASIL', 'Sub')
p('Objetivo: receber duas placas montadas, com uma unidade de reserva, reaproveitar a mecânica e os circuitos OEM pertinentes, e reduzir custo e solda local. O bloco térmico será fabricado pelo proprietário.')
tab(['Conclusão','Evidência'],[
('PCBWay · US$ 262,10','Cinco PCBs, SMT + THT de duas e frete FedEx ao Brasil. Componentes e importação ainda pendentes.'),
('JLCPCB · US$ 414,48 parciais','Cenário de tabela: montagem, peças atualmente encontradas e frete. PCB ENIG, faltas e taxas adicionais em aberto.'),
('BOM · 109 códigos auditados','75 códigos com estoque suficiente no catálogo; 34 pendentes antes de substituições. O trabalho de abastecimento é o maior obstáculo.'),
('Menos solda local','Pedir proposta turnkey e incluir chicote START pronto, cartucho, shunt e itens que a fábrica entregue separados. A instalação mecânica e a fiação de encaixe continuam locais.'),
],[167,318])
p('Caminho sugerido','Sub')
p('Pedir cotação turnkey à PCBWay e, em paralelo, cotar montagem com fornecedor regional. Usar a JLCPCB como rota concorrente se Global Sourcing e o carrinho resolverem as faltas com custo total menor. Comparar 1 e 2 placas montadas com 5 PCBs fabricadas.')
p('O presente relatório é base de decisão. A compra depende de autorização G3, gabarito conferido e BOM/CPL aprovados.')
src(1,2,3,4,5,7)

section('1 · Orçamento comparável')
story.append(Bars([('PCBWay · SMT em duas faces',[114.47,88.5,50.76],'US$ 253,73'),('PCBWay · SMT + THT',[114.47,96.87,50.76],'US$ 262,10')],262.10))
p('Barras: PCB, montagem e frete, nessa ordem. Calculadora PCBWay em 26/11: cinco placas 154 × 81 mm, quatro camadas, FR-4, 1,6 mm, ENIG, 1 oz interno e externo. Dois conjuntos montados; FedEx FICP US$ 50,76, 4–6 dias úteis de trânsito estimado. PCB 4–5 dias e serviço de montagem 5–6 dias cotados à parte; prazo de sourcing ainda pendente. O stackup interno da PCBWay difere do baseline de 0,5 oz.')
tab(['JLCPCB Standard duas faces','USD','Natureza'],[
('Setup + stencil','67,54','Tabela oficial'),
('SMT 1.184 juntas + cenário de 89 alimentadores','138,06','US$ 1,8944 + US$ 136,17. Confirmar cobrança e repetição por face'),
('THT manual 126 juntas + taxa de operação','5,65','Hipótese manual; confirmar rota do montador'),
('Peças SMT e THT encontradas','166,51','68 SMT + 7 THT, preços de catálogo no lote'),
('FedEx ao Brasil','36,72','Simulação 0,3–0,5 kg'),
('Subtotal parcial sem cupom','414,48','Soma calculada com valores sem arredondar'),
],[222,64,199])
p('A calculadora da JLCPCB retornou código 460, “you were automatically logged out of your account”. Ficaram sem preço a PCB 4L/ENIG, 34 códigos da BOM, inspeção, embalagem e eventual fixture. A tabela lista US$ 16,42 para fixture Standard rígido de 1–29 peças, quando aplicável.')
p('Frete JLCPCB econômico de US$ 10,28 a US$ 13,47, limitado a remessa de até US$ 100, fora do cenário atual. Não foi confirmada elegibilidade do CEP para nenhuma modalidade.')
src(1,2,3,5,6)

section('2 · Estoque e substituições')
story.append(Bars([('SMT · 89 códigos',[68,15,6],'68 disponíveis'),('THT · 20 códigos',[7,12,1],'7 disponíveis')],89))
p('Barras: estoque suficiente, insuficiente e sem correspondência exata. A consulta do BOM considerou MPN, fabricante, quantidade para duas unidades, mínimo e perdas quando publicados. A planilha traz as 109 linhas e a lista de candidatos com códigos JLCPCB, estoque e checagens.')
tab(['Ref.','Candidato encontrado','Decisão técnica'],[
('U302','LM5164DDAT · C2071198 · 195','TI lista o mesmo CI em DDA. Candidato preferencial; mudar apresentação no BOM depois de verificar mínimo e pad térmico.'),
('U406/U407/U417','SN74LVC2G74DCTRE6 · C1850266 · 558','Mesmo encapsulamento DCT, mas a TI marca obsoleto. Priorizar DCTR rastreável por sourcing. DCU não encaixa.'),
('C25/C29/C402; C24/C28','C2167322 · 8.928 / C597448 · 2.169','MPNs iguais aos originais no catálogo. Confirmar marca e seleção no visualizador.'),
('Q707','AO3400A · C20917 · 1.332.911','Conferir fabricante AOS e pinout SOT-23; candidato básico.'),
('C16–C19','Yageo C106856 · 4.185.697','33 nF X7R 0603, 50 V. Conferir capacitância efetiva no bootstrap.'),
('C10–C13; C310/C311','C13832 · 72.760 / C86054 · 27.671','Recalcular capacitância sob 53,5 V, tolerância e temperatura. Revisar ripple e estabilidade do buck.'),
('C404','Yageo C605213 · 3.000','180 nF 25 V 0603. Conferir timeout após derating.'),
],[109,162,214])
p('Fotografia de catálogo em 26/11. Quantidade em estoque é dinâmica e pode incluir rotas que só entram no pedido depois de chegarem ao armazém. Nenhum alternativo foi aplicado ao esquema ou à placa.')
src(4,7,20,21)

section('3 · O que fecha a montagem sem solda')
tab(['Grupo','Encaminhamento','Critério'],[
('Passivos e lógica','Validar candidatos 0603/1206/1210; procurar DCTR ativo e resistores de precisão pelo MPN exato.','Derating, tolerância, TCR, dissipação, temporização e limiares. Evitar arredondar divisores.'),
('Indutor do buck L301','Priorizar Coilcraft 68 µH de sourcing. Würth C5364067 é triagem.','Footprint, DCR, Isat/Irms e perdas a 300 kHz devem fechar.'),
('Capacitores C301/C302','Buscar Rubycon original em distribuidor e cotar sourcing.','4700 µF, 63 V, 30 × 30 mm e ripple de referência 3,49 Arms a 120 Hz.'),
('Filme, fusível e resistores THT','Cotação turnkey com WIMA, Schurter e resistores no valor nominal. R201 é 15 Ω/3 W.','Filme de saída: polipropileno e capacidade de pulso. Verificar alturas, furação, cartucho e rating DC.'),
('Acessórios externos','Pedir chicote do START com terminais montados e carcaça compatível. Cotar shunt, cartucho e conectores.','Checar furo, contato em sinal de baixa corrente, orientação, comprimento e encaixe nos conectores.'),
],[125,176,184])
p('Rotas de abastecimento','Sub')
p('<b>Turnkey:</b> montadora compra faltas em distribuidores autorizados e entrega todas as posições soldadas. Solicitar lista de substituições com aprovação prévia, custo de MOQ e inspeção do pad de U302 e do TPA3255.')
p('<b>JLCPCB:</b> usar estoque público e solicitar Global Sourcing para faltas. Em consignação, conferir regra de combinação de estoques, quantidade mínima e taxa de manuseio. Peças fora do armazém podem alongar o prazo.')
p('<b>Montagem regional:</b> preço em reais com envio consolidado das peças ao montador. Avaliar custo de aquisição e serviço por lote; pedir cotação SMT + THT e chicote pronto para que o proprietário faça só a instalação.')
src(2,6,7,8,17,18)

section('4 · Cupons e patrocínios')
tab(['Programa','Benefício e aplicação','Ação'],[(a,b,c) for a,b,c,_ in promo],[111,180,194])
p('Modele o desconto aplicado no carrinho como entrada. Base do relatório: US$ 0 de desconto. Para comparar um cupom de US$ 10 de PCBA, subtraia US$ 10 apenas após confirmar elegibilidade; refazer a conta com frete quando separar pedidos.')
p('Na PCBWay, os cupons de evento dependem de data, país, estoque e categoria. Para este lote, nenhum cupom de campanha foi confirmado. Solicitar eventuais créditos para PCBA no orçamento comercial.')
src(9,10,11,12,13,14,23,24)

section('5 · Parcerias e contatos')
tab(['Canal','O que pedir'],[(a,b) for a,b,_ in contacts],[185,300])
p('Proposta de patrocínio em uma página','Sub')
p('Título sugerido: “Recuperação de um subwoofer PS28 com placa Classe D”. Explicar o reaproveitamento de transformador, caixa e woofer; resumir o estado de CAD; descrever como será feita a primeira energização; anexar render autoral; pedir crédito para duas placas montadas e frete; listar entregas públicas que você aceita.')
p('Hardware aberto','Sub')
p('O repositório ainda informa ausência de licença de redistribuição. Se optar por publicar, separar CAD e documentação autorais de manual, modelos e materiais de terceiros. Escolher licença para a parte autoral e revisar marcas, privacidade e artefatos antes da publicação. Abertura do projeto e candidaturas dependem da decisão do proprietário. O concurso KiCad 2026 da PCBWay encerrou inscrições em junho e serve como referência para edições futuras.')
src(11,12,14,15,16,17,18,19,25)

section('6 · Execução e decisão de pedido')
tab(['Etapa','Entrega para avançar'],[
('1. Conferir encaixe','Gabarito 1:1 a 100%; confirmar barra de 50 mm, quatro fixações OEM, perfil U, altura dos capacitores e alcance dos chicotes.'),
('2. Pedir propostas','Encaminhar Gerber, BOM e CPL quando autorizados; cotar 1 e 2 unidades, SMT/THT e aquisição turnkey. Pedir estoque, prazo, preços em moeda original e frete no CEP.'),
('3. Aprovar alternativas','Cada troca com código, fabricante, datasheet, revisão elétrica e mecânica e custo. Cotar disponibilidade do original quando a troca exigir reroteamento.'),
('4. Comparar custo entregue','Somar PCB, montagem, materiais, perdas, mínimos, acessórios, frete, tributos e taxas; aplicar apenas cupom aceito no checkout. Registrar câmbio real e data.'),
('5. Fechar pacote e G3','Conferir G1, G2, fit e desenho de stackup, posições/polaridade por face, DFM e lista de DNP. Confirmar THT grande, porta-fusível e itens fornecidos à parte. Associar a versão aprovada a checksum.'),
('6. Receber e instalar','Inspeção de reflow e THT, conferir peças e fixações, montar bloco térmico local. Primeira energização controlada sem woofer e verificação do offset diferencial nos limites do projeto.'),
],[134,351])
p('Critério para escolher','Sub')
p('Compare custo total entregue e esforço local para a mesma quantidade de unidades funcionais. PCBWay SMT + THT custa US$ 8,37 a mais no serviço que SMT. A decisão depende do preço das peças, da taxa de importação e do custo de completar as faltas na segunda rota.')
p('Envio internacional','Sub')
p('A Receita Federal distingue compras de sites certificados e não certificados. O relatório deixa tributos e desembaraço como entradas até o fabricante ou transportador fornecerem a composição. Confirme condição de frete, valor declarado e quem recolhe cada taxa. O CEP não foi incluído no documento.')
src(1,5,6,15,16,22)

section('7 · Solicitação de orçamento pronta para envio')
p('Assunto: PS28 Class-D amplifier · turnkey prototype quote','Sub')
p('Hello, please quote five bare PCBs with one and two units assembled as separate options. The 154 × 81 mm board uses four layers, 1.6 mm FR-4, green solder mask, ENIG, and 1 oz outer copper. Please specify available inner copper and stackup. Assembly is on both sides, with 207 SMT and 28 THT placements per board.')
p('Please quote complete parts sourcing, including any stock gaps and MOQ/attrition, and solder all THT positions. Send the proposed substitutions and their manufacturer part numbers for approval before assembly. Please list PCB, assembly, parts, setup, fixtures, inspection, and shipping to Brazil separately, along with production and sourcing lead times, Incoterm and duties handling.')
p('Could you also state whether a starter wire harness may be supplied terminated for installation, which accessories are shipped loose, and which first-order, educational or sponsorship discounts may be applied to this exact PCBA order? The heatsink block is out of scope.')
p('Materiais para anexar após aprovação','Sub')
p('Gerbers e Excellon, esquema, BOM de compra, BOM/CPL separados por face, lista de THT, imagem da placa, revisão e hash. Para serviço completo, identificar THT que deve ser montado, sem marcá-lo como DNP. Informar o CEP apenas no canal privado de cotação.')
p('Perguntas para reduzir custo','Sub')
p('Qual é a menor quantidade montável? Há cobrança duplicada por peça usada em ambas as faces? Os maiores THT podem ser soldados pela fábrica? As peças de falta podem ser obtidas no mesmo pedido? Quanto muda em prazo, preço e risco com BOM exata? O orçamento cobre embalagem e inspeção?')
src(2,3,6,7,15,16)

section('8 · Anexo de alternativas')
p('MPNs com estoque no levantamento. Códigos sem equivalente fechado aparecem na página seguinte e no arquivo editável. Estoque não representa reserva física.')
tab(['Referências','Código / MPN','Estoque','Conferência'],[
(r['Referências'],r['Candidato']+' / '+r['MPN'],r['Estoque'],r['Verificação antes de liberar'])
for r in alt if r['Candidato'] and r['MPN']
][:12],[105,136,51,193])
p('Prioridade: validar primeiro o mesmo CI e os matches de MPN; em seguida, comparar custo e risco dos passivos. O DCTRE6 é obsoleto apesar de aparecer na lista de estoque. Lotes antigos requerem confirmação.', 'Small')
src(4,20,21)

section('9 · Anexo de sourcing')
tab(['Referências','Código / MPN','Estoque','Conferência'],[
(r['Referências'],r['Candidato']+' / '+r['MPN'] if r['Candidato'] else 'Sourcing',r['Estoque'] or '—',r['Verificação antes de liberar'])
for r in [r for r in alt if r['Candidato'] and r['MPN']][12:]+[r for r in alt if not r['Candidato'] or not r['MPN']]
],[105,136,51,193])
src(4,7,8)

section('10 · Fontes e planilha de trabalho')
for i,(name,url) in enumerate(paths,1):
 p(f'<b>{i:02}</b> · <link href="{escape(url)}" color="#006A73">{escape(name)}</link>','Small')
p('Dados anexos','Sub')
p('PS28-cotacao-e-BOM.xlsx · Orçamento editável, BOM consultada, alternativas, cupons, contatos, fontes e gráfico. As células amarelas são entradas. Totais que dependem de preços em aberto ficam vazios. Os cenários parciais permanecem visíveis.')
p('PS28 · Git 3a3d7a5fdf4e. Fontes internas: docs/production-cost-review.md, docs/requirements.md, BOM de compra e relatório de liberação FAB-001.')
def footer(canvas,doc):
 canvas.setStrokeColor(teal);canvas.line(52,45,543,45)
 canvas.setFont('DV',8);canvas.setFillColor(navy)
 canvas.drawString(52,31,'PS28  /  Engenharia e compras  /  26 NOV 2026')
 canvas.drawRightString(543,31,str(doc.page))
doc=SimpleDocTemplate(str(base/'PS28-relatorio-de-cotacao.pdf'),pagesize=A4,leftMargin=55,rightMargin=55,topMargin=45,bottomMargin=56,title='PS28 | Cotação, montagem e alternativas',author='Projeto PS28')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
