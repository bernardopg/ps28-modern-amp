import csv
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.sax.saxutils import escape

from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Table, TableStyle

ROOT = Path(__file__).resolve().parent
PTAX = 5.8825
JLC_DISPLAY = 5.50
DUTY = 0.60
ICMS = 0.17
IOF = 0.035
SCENARIOS = [
    ("PCBWay · desconto exibido", 114.47, 96.87, None, 50.76, 30, "Peças a cotar"),
    ("PCBWay · sem desconto", 114.47, 96.87, None, 50.76, 0, "Peças a cotar"),
    ("JLCPCB · parcial com UPS", 185.36, 1140.02, 949.06, 339.53, 0, "Peças e trocas em aberto"),
]
NAVY = "153B56"
TEAL = "00817C"
PALE = "EAF3F6"
SOURCES = [
    ("Receita Federal", "https://www.gov.br/receitafederal/pt-br/assuntos/aduana-e-comercio-exterior/manuais/remessas-postal-e-expressa/topicos/tributacao"),
    ("ICMS Minas Gerais", "https://www.fazenda.mg.gov.br/empresas/legislacao_tributaria/decretos/2025/d49012_2025.html"),
    ("IOF, art. 15-B", "https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2007/decreto/d6306compilado.htm"),
    ("Banco Central", "https://dadosabertos.bcb.gov.br/dataset/dolar-americano-usd-todos-os-boletins-diarios"),
    ("Frete JLCPCB", "https://jlcpcb.com/pt/shipping"),
    ("Frete PCBWay", "https://www.pcbway.com/orderonline.aspx"),
    ("Desembaraço FedEx", "https://www.fedex.com/pt-br/ancillary-clearance-service.html"),
]


def workbook():
    book = load_workbook(ROOT / "PS28-cotacao-e-BOM.xlsx")
    sheet = book.create_sheet("Cotação após upload", 0)
    book.active = 0
    sheet.append(["PS28 · 26/11/2026", "Premissas editáveis", "Fonte ou condição"])
    sheet.append(["PTAX BRL/USD", PTAX, "Venda em 25/11/2026"])
    sheet.append(["BRL/USD exibido pela JLCPCB", JLC_DISPLAY, "Aproximado. O portal indica pagamento em USD."])
    sheet.append(["Imposto de importação", DUTY, "RTS fora do Remessa Conforme"])
    sheet.append(["ICMS MG", ICMS, "Carga equivalente no RTS. Cálculo por dentro."])
    sheet.append(["IOF cartão", IOF, "Sem spread, taxa administrativa ou seguro"])
    sheet.append([])
    sheet.append(["Cenário", "PCB", "Montagem", "Peças", "Frete", "Desconto", "Moeda da origem", "Base USD", "Base BRL", "II BRL", "ICMS BRL", "IOF BRL", "Entregue BRL", "Entregue USD eq.", "Cobertura"])
    for row, (name, pcb, service, parts, freight, discount, scope) in enumerate(SCENARIOS, 9):
        jlc = name.startswith("JLCPCB")
        sheet.append([
            name, pcb, service, parts, freight, discount, "BRL" if jlc else "USD",
            f'=IF(G{row}="BRL",(SUM(B{row}:E{row})-F{row})/$B$3,SUM(B{row}:E{row})-F{row})',
            f'=H{row}*$B$2', f'=I{row}*$B$4', f'=(I{row}+J{row})*$B$5/(1-$B$5)',
            f'=I{row}*$B$6', f'=SUM(I{row}:L{row})', f'=M{row}/$B$2', scope,
        ])
    sheet.append([])
    sheet.append(["A JLCPCB arredonda as linhas do portal. A diferença de R$ 0,01 está conciliada na linha de serviço."])
    sheet.append(["A PCBWay exibiu o desconto de US$ 30. Confirme aplicação e valor líquido na fatura."])
    sheet.append(["Preencha a coluna Peças no cenário PCBWay ao receber a proposta turnkey."])
    sheet.append(["As demais abas de orçamento e gráficos preservam a rodada de referência anterior."])
    for name, url in SOURCES:
        sheet.append([name, url])
        sheet.cell(sheet.max_row, 2).hyperlink = url
    for row in range(13, 17):
        sheet.merge_cells(start_row=row, start_column=1, end_row=row, end_column=8)

    audit = book.create_sheet("Auditoria JLCPCB", 1)
    with (ROOT.parent / "jlcpcb-auditoria-bom-portal.csv").open(newline="") as stream:
        for line in csv.reader(stream):
            audit.append(line)
    audit.auto_filter.ref = audit.dimensions

    for tab, widths, headers in (
        (sheet, (37, 14, 15, 14, 14, 13, 19, 15, 16, 15, 15, 15, 17, 19, 29), {1, 8}),
        (audit, (13, 31, 31, 14, 29, 25, 17), {1}),
    ):
        tab.freeze_panes = "B9" if tab is sheet else "B2"
        tab.sheet_view.showGridLines = False
        for index, width in enumerate(widths, 1):
            tab.column_dimensions[get_column_letter(index)].width = width
        for row in tab.iter_rows():
            for cell in row:
                header = cell.row in headers
                cell.font = Font(name="Arial", size=10, bold=header, color="FFFFFF" if header else NAVY)
                cell.alignment = Alignment(vertical="center")
                if header or cell.row % 2 == 0:
                    cell.fill = PatternFill("solid", fgColor=NAVY if header else PALE)
    for row in range(2, 7):
        sheet.cell(row, 2).fill = PatternFill("solid", fgColor="FFF0BA")
        sheet.cell(row, 2).number_format = "0.0000" if row < 4 else "0.0%"
    for row in range(9, 12):
        for col in (2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14):
            sheet.cell(row, col).number_format = "#,##0.00"
    for row in (9, 10):
        sheet.cell(row, 4).fill = PatternFill("solid", fgColor="FFF0BA")
    chart = BarChart()
    chart.type = "bar"
    chart.title = "Estimativas parciais entregues · R$"
    chart.add_data(Reference(sheet, min_col=13, min_row=8, max_row=11), titles_from_data=True)
    chart.set_categories(Reference(sheet, min_col=1, min_row=9, max_row=11))
    chart.legend = None
    chart.width = 21
    sheet.add_chart(chart, "I13")
    book.save(ROOT / "PS28-cotacao-atualizada.xlsx")


def number(value):
    return f"{value:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")


def landed(usd):
    base = usd * PTAX
    duty = base * DUTY
    icms = (base + duty) * ICMS / (1 - ICMS)
    iof = base * IOF
    return base, duty, icms, iof, base + duty + icms + iof


def report():
    for alias, filename in (("DV", "DejaVuSans.ttf"), ("DVB", "DejaVuSans-Bold.ttf")):
        pdfmetrics.registerFont(TTFont(alias, "/usr/share/fonts/TTF/" + filename))
    ink = colors.HexColor("#" + NAVY)
    teal = colors.HexColor("#" + TEAL)
    pale = colors.HexColor("#" + PALE)
    style = {
        "title": ParagraphStyle("title", fontName="DVB", fontSize=24, leading=29, textColor=ink, spaceAfter=14),
        "sub": ParagraphStyle("sub", fontName="DVB", fontSize=13, leading=17, textColor=teal, spaceBefore=8, spaceAfter=6),
        "body": ParagraphStyle("body", fontName="DV", fontSize=9.6, leading=14, textColor=ink, spaceAfter=8),
        "cell": ParagraphStyle("cell", fontName="DV", fontSize=8.1, leading=11, textColor=ink),
        "head": ParagraphStyle("head", fontName="DVB", fontSize=8.1, leading=11, textColor=colors.white),
    }
    story = []

    def paragraph(value, formatting="body"):
        story.append(Paragraph(value, style[formatting]))

    def table(headers, rows, widths):
        cells = [[Paragraph(escape(str(v)), style["head" if i == 0 else "cell"])
                  for v in row] for i, row in enumerate([headers, *rows])]
        result = Table(cells, colWidths=widths, hAlign="LEFT")
        result.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), ink),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [pale, colors.white]),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ]))
        story.append(result)

    paragraph("PS28 · Cotação após upload", "title")
    paragraph("26 nov 2026 · revisão 3a3d7a5fdf4e · 5 PCBs, 2 montadas · Brasil")
    paragraph("A PCBWay já precificou a fabricação e a montagem SMT + THT. Falta cotar o fornecimento dos componentes. A JLCPCB exibiu preço com 81 linhas de materiais, ainda com posições omitidas e equivalências pendentes.")
    table(["Linha de custo", "PCBWay", "JLCPCB Standard"], [
        ("Fabricação ENIG 4L", "US$ 114,47", "R$ 185,36"),
        ("Serviço e taxas PCBA", "US$ 96,87", "R$ 1.140,03"),
        ("Peças", "A cotar", "R$ 949,06 parciais"),
        ("Frete ao Brasil", "US$ 50,76 · FedEx FICP", "R$ 339,53 · UPS a 1,29 kg"),
        ("Desconto exibido", "US$ 30,00 · sujeito à revisão", "Sem desconto aplicado"),
        ("Subtotal com frete", "US$ 232,10 com desconto ou US$ 262,10 sem", "R$ 2.613,97 na conversão de exibição"),
    ], [153, 155, 181])
    paragraph("Estimativa entregue em Minas Gerais", "sub")
    rows = []
    for name, pcb, service, parts, freight, discount, _ in SCENARIOS:
        usd = (pcb + service + (parts or 0) + freight - discount) / (JLC_DISPLAY if name.startswith("JLCPCB") else 1)
        _, duty, icms, iof, total = landed(usd)
        rows.append((name, number(usd), number(duty), number(icms), number(iof), number(total / PTAX), number(total)))
    table(["Cenário parcial", "Base US$", "II R$", "ICMS R$", "IOF R$", "Total US$ eq.", "Total R$"], rows, [139, 51, 58, 57, 48, 64, 72])
    paragraph("Premissas. PTAX de venda de 25/11/2026 a R$ 5,8825/US$. Conversão de exibição JLCPCB de R$ 5,50/US$. No RTS fora do Remessa Conforme, II de 60%, ICMS/MG de 17% por dentro e IOF de 3,5% no cartão internacional. Cálculo com frete e sem seguro. A estimativa usa a fatura líquida no cenário com desconto. Spread, taxa de courier e validação do CEP seguem em aberto.")
    paragraph("O preço completo depende da lista final de componentes e dos encargos do courier. Cada US$ 100 adicionados à fatura equivalem a cerca de R$ 1.154,56 no cenário fiscal.")
    paragraph(" · ".join(f'<link href="{url}" color="#00817C">{escape(name)}</link>' for name, url in SOURCES))
    story.append(PageBreak())
    paragraph("Montagem completa", "title")
    paragraph("JLCPCB", "sub")
    paragraph("A importação reconheceu 235 posições. O portal sinalizou 204 confirmadas, 14 em falta e 17 sem seleção. A auditoria por designador encontrou 27 MPNs divergentes. O rascunho parcial exclui posições pendentes. C1 apareceu como SMD em um footprint radial, C24/C28 passaram de C0G a X7R e C313 foi cotado em 50 V em uma posição especificada para 100 V.")
    paragraph("Qualificar as trocas e encaminhar os itens faltantes para Global Sourcing ou pré-encomenda. Priorizar o bulk C301/C302, L301, F301, os capacitores de filme e os conectores. Conferir R203, cujo modelo é provisório, e validar pin 1, polaridade e rotação nas duas faces.")
    paragraph("PCBWay", "sub")
    paragraph("O formulário está preenchido com 207 posições SMT e 28 THT por placa, ambas as faces, ordem das camadas, Brasil e FedEx FICP. A ferramenta do Chrome recusou anexar arquivos por restrição da raiz do workspace. Anexar o ZIP de Gerbers, a BOM da PCBWay e o CPL para receber o preço de componentes, MOQ e prazos.")
    paragraph("Condições para entrega pronta para instalar", "sub")
    paragraph("1. Validar todas as posições da BOM com MPN, embalagem, estoque e processo de montagem. Confirmar somente as equivalências amparadas por datasheet e footprint.")
    paragraph("2. Revisar DFM, stackup, depanelização, folgas no gabarito 1:1 e evidência de inspeção do PowerPAD e do THT. Confirmar embalagem e o preço com cinco placas fabricadas e duas montadas.")
    paragraph("3. Incluir o chicote START terminado, fusível e shunt na proposta. O proprietário fará o bloco térmico e a instalação no gabinete. A fabricação depende do G3.")
    paragraph("Planilha e histórico", "sub")
    paragraph("A planilha atualizada inclui as premissas, cálculo fiscal editável, gráfico e auditoria das 235 posições. As páginas seguintes guardam as estimativas iniciais, alternativas, contatos, cupons e opções de patrocínio. Para valores desta rodada, use as duas primeiras páginas.")

    def footer(canvas, doc):
        canvas.setFillColor(ink)
        canvas.setFont("DV", 8)
        canvas.drawString(53, 31, "PS28  /  Cotação autenticada  /  26 NOV 2026")
        canvas.drawRightString(542, 31, str(doc.page))

    with TemporaryDirectory() as folder:
        addendum = Path(folder) / "atualizacao.pdf"
        doc = SimpleDocTemplate(str(addendum), pagesize=A4, leftMargin=53, rightMargin=53,
                                topMargin=38, bottomMargin=53, title="PS28 | Cotação após upload")
        doc.build(story, onFirstPage=footer, onLaterPages=footer)
        output = ROOT / "PS28-relatorio-atualizado.pdf"
        output.unlink(missing_ok=True)
        subprocess.run(["pdfunite", str(addendum), str(ROOT / "PS28-relatorio-de-cotacao.pdf"),
                        str(output)], check=True)


if __name__ == "__main__":
    workbook()
    report()
