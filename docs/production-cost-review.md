# Revisão de custo e preparação do pedido — 2026-11-26

Objetivo: uma unidade funcional com a PCB principal nova. Comparar inicialmente
duas unidades montadas (uma reserva), com alternativas de lote conforme MOQ da
fábrica. Preamp/limiter, T1 com retificação CT, woofer, gabinete, dissipador e
furação da PCB OEM são a base. O proprietário autorizou considerar mudanças no
painel se reduzirem o custo. A autorização não libera fabricação ou energização.

## Cotação online da placa atual

Consulta em 26/11/2026 para a revisão `3a3d7a5fdf4e`, com cinco PCBs e
duas unidades montadas. PCBWay: FR-4 verde, quatro camadas, 154 × 81 mm,
1,6 mm, ENIG, 1 oz externo e interno. O formulário padrão da PCBWay oferece
1 oz interno como mínimo. Essa condição difere do baseline de 0,5 oz interno
da JLCPCB e precisa entrar na revisão de stackup antes do pedido.
O bloco térmico será feito localmente pelo proprietário e está fora da cotação.

### Atualização com BOM e CPL no portal

Em 26/11/2026, o proprietário anexou BOM e CPL à JLCPCB. A revisão segue
`3a3d7a5fdf4e`, com cinco PCBs fabricadas e duas montadas. Os preços abaixo
substituem o cenário de tabela para os itens que os portais conseguiram cotar.

| Linha | JLCPCB Standard, duas faces, parcial | PCBWay turnkey, duas faces |
|---|---:|---:|
| Fabricação | R$ 185,36 | US$ 114,47 |
| Mão de obra e taxas da montagem | R$ 1.140,03 | US$ 96,87 |
| Componentes | R$ 949,06 (81 linhas do portal) | Pendente |
| Frete Brasil | R$ 339,53, UPS, calculadora a 1,29 kg | US$ 50,76, FedEx FICP, 0,72 kg |
| Desconto visível | Nenhum aplicado | −US$ 30,00, sujeito à revisão |
| **Subtotal exibido ou calculado** | **R$ 2.613,97 com frete** | **US$ 232,10 com desconto, US$ 262,10 sem** |

Na JLCPCB, o portal exibiu **R$ 2.274,44** antes do frete. As linhas
arredondadas somam um centavo a mais. A montagem mostra R$ 283,26 de setup,
R$ 90,97 de estêncil, R$ 622,35 de carregamento de alimentadores, R$ 23,99
de SMT, R$ 25,75 de trabalho manual, R$ 90,97 de dispositivos de montagem e
R$ 2,75 de embalagem. Prazo padrão exibido: PCB 3–4 dias, montagem 6–7 dias.
Para 1,29 kg, a calculadora listou UPS R$ 339,53, DHL R$ 343,65 e FedEx
R$ 371,32. A linha econômica tem teto de US$ 100. Fretes calculados para
Brasil dependem da validação do CEP e da embalagem no checkout.
[Calculadora de frete JLCPCB](https://jlcpcb.com/pt/shipping)

Na PCBWay, foram preenchidos escopo turnkey com 207 posições SMT e
28 THT por placa, ordem das quatro camadas, destino Brasil e FedEx FICP.
A página recalculou o preço com o desconto automático após selecionar o
frete. O campo de instruções pede alternativas aprovadas por MPN, sourcing,
MOQ/perdas, inspeção, depanelização, embalagem e acessórios separados.
O Chrome DevTools negou o upload por caminho fora das raízes de workspace
configuradas. Para cotar componentes com a equipe da PCBWay, a etapa de
anexos precisa receber o ZIP de Gerbers e os CSVs de BOM PCBWay e CPL.
Nenhum pedido foi realizado.

#### Estimativa entregue em Minas Gerais

Simulação para pessoa física no RTS fora do Remessa Conforme, com seguro
zero e frete incluído no valor da remessa. Imposto de importação de 60%,
ICMS/MG de 17% calculado por dentro sobre o valor aduaneiro mais o imposto
federal, e IOF de 3,5% sobre a cobrança internacional no cartão. PTAX venda
de 25/11/2026, R$ 5,8825/US$, usada para comparar as duas fabricantes.
Em 26/11 a consulta à série ainda veio vazia. A JLCPCB exibe BRL como
referência e informa pagamento em USD. Seus valores em dólar foram
estimados pela conversão de exibição de aproximadamente R$ 5,50/US$.
[Receita Federal](https://www.gov.br/receitafederal/pt-br/assuntos/aduana-e-comercio-exterior/manuais/remessas-postal-e-expressa/topicos/tributacao) ·
[SEF/MG](https://www.fazenda.mg.gov.br/empresas/legislacao_tributaria/decretos/2025/d49012_2025.html) ·
[IOF, art. 15-B](https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2007/decreto/d6306compilado.htm) ·
[PTAX, Banco Central](https://dadosabertos.bcb.gov.br/dataset/dolar-americano-usd-todos-os-boletins-diarios)

| Cenário | Base USD | Base BRL | II BRL | ICMS BRL | IOF BRL | Entregue USD equivalente | Entregue BRL |
|---|---:|---:|---:|---:|---:|---:|---:|
| PCBWay, com desconto na fatura | 232,10 | 1.365,33 | 819,20 | 447,43 | 47,79 | **455,55** | **2.679,74** |
| PCBWay, sem desconto | 262,10 | 1.541,80 | 925,08 | 505,27 | 53,96 | **514,43** | **3.026,11** |
| JLCPCB, parcial com UPS | 475,27 | 2.795,76 | 1.677,46 | 916,20 | 97,85 | **932,81** | **5.487,27** |

Cálculo com arredondamento no fim. O câmbio da fatura e o do despacho
podem divergir da PTAX de referência. Taxas administrativas de courier e
spread do emissor dependem da contratação. A linha com desconto assume
que o valor líquido constará da fatura para fins aduaneiros. Cada US$ 100
adicionais em componentes, frete ou serviço incluídos na fatura acrescentam
aproximadamente US$ 196,27 equivalentes ou R$ 1.154,56 no cenário fiscal.
[Taxas de desembaraço FedEx](https://www.fedex.com/pt-br/ancillary-clearance-service.html)

#### Fechamento para montagem completa

- **JLCPCB.** O portal reconheceu 235 posições, com 204 assinaladas como
  confirmadas, 14 em falta de estoque e 17 sem seleção. A conferência
  por referência identificou 191 MPNs iguais após normalização, 27
  divergências e as mesmas 17 sem seleção. A cotação parcial avançou com
  posições omitidas. A JLCPCB também exibiu R203 (C2089352) com modelo de
  posicionamento provisório. Conferir a orientação nas duas faces segue
  pendente. O [CSV de auditoria](quotes/2026-11-26/jlcpcb-auditoria-bom-portal.csv)
  registra a revisão de cada posição. Nenhuma troca automática foi aprovada.
- **Incompatibilidades prioritárias.** Recuperar o radial previsto em C1,
  pois o portal ofereceu um capacitor SMD. Restaurar o dielétrico C0G em
  C24/C28 e os 100 V especificados para C313, onde o portal ofereceu 50 V.
  Revisar resistores de supervisão
  de 0,1%, capacitores de bootstrap e os flip-flops U406/U407/U417 antes
  de liberar qualquer alternativa. U302 em LM5164DDAT é candidato em
  embalagem comercial diferente com o mesmo encapsulamento TI DDA.
- **Abastecimento.** Pedir Global Sourcing ou pré-encomenda JLCPCB para
  os itens faltantes e proposta turnkey por MPN da PCBWay. Priorizar
  C301/C302, L301, F301, C22/C23/C26/C27 e os conectores sem seleção.
  O piloto em cada fábrica só fica completo com cobertura das 207
  posições SMT e 28 THT por placa, originais ou equivalentes aprovados,
  com MOQ, perdas, prazo e processo THT discriminados.
- **Entrega pronta para instalar.** Confirmar proteção térmica e folgas no
  gabarito 1:1, stackup 4L/ENIG, depanelização, inspeção do PowerPAD e
  evidência de inspeção THT. Cotar chicote START terminado, fusível e
  shunt como acessórios. O bloco térmico e a instalação no gabinete
  permanecem locais. Conferir CPL, polaridade e pin 1 após qualquer troca,
  aprovar DFM e obter o G3 antes da fabricação.

### Valores de referência da primeira rodada

| Item PCBWay | SMT em duas faces | SMT + THT |
|---|---:|---:|
| Fabricação de cinco PCBs, 4–5 dias | US$ 114,47 | US$ 114,47 |
| Serviço de montagem de duas unidades, 5–6 dias | US$ 88,50 | US$ 96,87 |
| FedEx FICP ao Brasil, 4–6 dias de trânsito estimados | US$ 50,76 | US$ 50,76 |
| **Subtotal de PCB, montagem e frete** | **US$ 253,73** | **US$ 262,10** |

A montagem SMT considera 207 componentes por PCB, 89 MPNs SMD e U1 na
categoria de CI de mais de 16 pinos. A opção SMT + THT acrescenta as 28
posições manuais do BOM. O cálculo do frete usou o lote de cinco PCBs, com
peso cubado de aproximadamente 0,72 kg, e lista também FedEx IP a US$ 53,69
e DHL a US$ 74,41. O calculador consultado precifica o destino por país.
Confirmação específica do CEP, preço de fornecimento de componentes,
acessórios externos, tributos e desembaraço dependem da proposta e do checkout.
Os valores acima são da calculadora do fornecedor, sujeitos à revisão dos
arquivos de fabricação e montagem.
[Calculadora PCBWay](https://www.pcbway.com/orderonline.aspx) ·
[Condições de montagem PCBWay](https://www.pcbway.com/pcb-assembly.html)

### Dossiê de comparação e patrocínio

O [dossiê de 26/11/2026](quotes/2026-11-26/README.md) reúne o
[relatório atualizado](quotes/2026-11-26/delivery/PS28-relatorio-atualizado.pdf),
a [planilha editável](quotes/2026-11-26/delivery/PS28-cotacao-atualizada.xlsx)
e os arquivos usados nas duas fabricantes. O relatório reúne orçamento,
curvas de custo por serviço, contatos, cupons, patrocínio e roteiro de execução.
A planilha preserva os 109 resultados da consulta ao catálogo e os candidatos
com código e estoque. As alternativas são propostas para aprovação, sem
troca aplicada no KiCad.

### Conferência no Chrome autenticado

- A JLCPCB aceitou os Gerbers da revisão `3a3d7a5fdf4e`, reconheceu quatro
  camadas e 81 × 154 mm e abriu o rascunho Standard para duas montagens em
  ambas as faces, em lote de cinco PCBs. Com ENIG e PCBA selecionados, o
  **preço Web exibido para a PCB nesta etapa foi R$ 185,36** e a estimativa
  DHL para o Brasil foi **R$ 234,20**. Montagem, alimentadores, peças e THT
  estavam sem preço até processar BOM e CPL. A JLCPCB acrescentou bordas
  técnicas, indicando 154 × 91 mm antes de depanelar.
- A página autenticada da PCBWay reproduziu **US$ 114,47** para cinco
  placas e **US$ 96,87** de montagem SMT + THT para duas delas. A lista de
  envio para Brasil mostrou **FedEx FICP US$ 50,76**, 4–6 dias úteis.
  Componentes, taxas de importação e frete no CEP seguem sujeitos à proposta.
- A conta PCBWay mostrou cupons de **US$ 5 para PCB** (mínimo US$ 50,
  válido até 26/12/2026) e **US$ 15 para SMT** (mínimo US$ 100, até
  26/12/2026, categoria sem componentes IC). A taxa SMT + THT isolada de
  US$ 96,87 fica abaixo desse mínimo. A conta também mostrou cupons gerais
  de US$ 5 válidos até 24/02/2027. Aplicação efetiva e combinação dependem
  dos itens reconhecidos no carrinho. Nenhum desconto foi deduzido.
- O Chrome DevTools recusou o primeiro envio das duas planilhas por caminho
  fora das raízes de workspace configuradas. O proprietário anexou os arquivos
  à JLCPCB na rodada seguinte e a cotação foi retomada. A autorização cobre
  upload para cotação, sem pedido de fabricação ou pagamento.

- **JLCPCB Standard, duas faces, duas placas montadas.** Setup e stencil
  US$ 67,54, colocação de 1.184 juntas SMT US$ 1,89, cenário de 89
  alimentadores US$ 136,17, THT manual de 126 juntas US$ 5,65 com taxa por
  ordem, peças cotadas US$ 166,51 e FedEx US$ 36,72. Total parcial
  **US$ 414,48**, com cálculo sem arredondamento intermediário. PCB ENIG,
  faltas de componentes, embalagem, inspeção, possível fixture e valores
  efetivos de importação seguem em aberto. A calculadora de PCB/PCBA retornou
  código 460 e solicitou sessão autenticada. A taxa efetiva de alimentadores
  depende do carrinho e pode variar em relação ao cenário.
- **Trocas de menor impacto.** LM5164DDAT (C2071198) é a mesma função e o
  mesmo DDA em outra apresentação. O catálogo também retornou códigos
  para os MPNs originais C24/C28, C25/C29/C402 e Q707. Para os
  flip-flops DCT, o DCTRE6 em estoque está obsoleto na TI. Priorizar
  DCTR de canal rastreável. Candidatos de capacitores e resistores exigem
  revisão de capacitância efetiva, temporização, valores, potência e
  encapsulamento. O bulk, L301 e vários THT ainda exigem sourcing ou
  equivalência comprovada.
- **Desconto.** O guia JLCPCB descreve US$ 70 distribuídos por serviços,
  incluindo cupom de US$ 10 para PCBA. PCBWay publica US$ 5 ao novo
  indicado. Ambos têm programas de patrocínio sujeitos a avaliação.
  Elegibilidade, valor final e categoria de cupom precisam ser confirmados
  na conta. O orçamento-base assume desconto zero.
  A Black Friday JLCPCB de 18/11 a 02/12/2026 (ET) tem cupons por serviço
  sujeitos à disponibilidade. A oferta PCBWay de montagem por US$ 29
  exige até 200 peças por PCB e 100 MPNs, abaixo das 235 posições e dos
  109 pares fabricante/MPN da candidata.
- **Menos trabalho local.** Comparar duas propostas turnkey de 1/2
  unidades montadas, deixando o bloco térmico local. Contatos para cotar:
  PCBWay, JLCPCB, Vertex PCB e MGS. LIPS Maker/UFMG é uma opção de
  parceria de prototipagem, sujeita a disponibilidade. Pedir chicote
  terminado, solda SMT + THT e acessórios junto com a placa.

[Cupons JLCPCB](https://jlcpcb.com/help/article/how-do-i-use-a-coupon-for-my-order) ·
[Patrocínio JLCPCB](https://jlcpcb.com/cooperation) ·
[Patrocínio PCBWay](https://www.pcbway.com/sponsor.html) ·
[Sourcing JLCPCB](https://jlcpcb.com/help/article/pcba-parts-sourcing-instruction) ·
[LM5164DDAT](https://www.ti.com/product/LM5164/part-details/LM5164DDAT)

[Black Friday JLCPCB 2026](https://jlcpcb.com/events/black-friday-2026) ·
[Regras PCBWay US$ 29](https://www.pcbway.com/blog/PCB_Assembly/How_to_Get_29_PCB_Assembly_and_Meet_the_Requirements_e334dbde.html)

### Disponibilidade e custo das peças

Consultados 109 pares fabricante/MPN do BOM na JLCPCB para duas unidades.
Entre os **89 MPNs SMT**, 68 tinham estoque suficiente para a quantidade
simulada (166 de 207 posições por placa), por **US$ 159,73** em componentes.
Outros 15 tinham estoque insuficiente e seis ficaram sem correspondência
exata. Entre os 20 códigos da montagem manual, sete estavam disponíveis,
por **US$ 6,78**, e 13 ficaram pendentes. Consultas de catálogo incluem
quantidade mínima e perdas quando informadas. U1 estava disponível sob
`C468240`, a US$ 6,1666 por peça. Entre as faltas estão U302, U406/U407/U417,
os quatro capacitores bootstrap e parte dos resistores de precisão.

O subtotal de peças da JLCPCB serve de referência para a proposta turnkey da
PCBWay, cujo preço de componentes é próprio. Para JLCPCB Standard duas faces,
setup, stencil, 1.184 juntas SMT e 89 alimentadores a uma cobrança por MPN
somam **US$ 205,60** como cenário de taxas. Com os 68 códigos cotados e
FedEx ao Brasil de US$ 36,72, esse cenário já soma **US$ 402,05** antes da
PCB, dos MPNs faltantes, de THT, da eventual repetição de alimentador por
face e de outras taxas. A calculadora de fabricação da JLCPCB retornou erro
para a configuração. O total daquele fornecedor permanece em aberto.
[Catálogo JLCPCB](https://jlcpcb.com/parts) ·
[Tabela de taxas](https://jlcpcb.com/help/article/pcb-assembly-price)

Para a próxima cotação turnkey, pedir à PCBWay preço discriminado da
opção SMT + THT e lista de substituições, MOQ e prazo. A tarifa de serviço
dessa opção fica US$ 8,37 acima da montagem apenas SMT no simulador.
Manter a seleção elétrica atual até que qualquer substituto seja conferido.

## Preço público e composição do lote

PCB atual com 154 × 81 mm, quatro camadas, 1,6 mm, cobre externo 1 oz,
acabamento ENIG e máscara verde. O rascunho de cotação separa **51 SMD na
frente, 156 SMD no verso e 28 posições manuais**. São 592 pads SMD numerados e
89 MPNs SMD distintos. Pontos de teste, fixações e DNP ficam fora da compra.

| Montagem JLCPCB | Setup + stencil por lote | Condição |
|---|---:|---|
| Standard, duas faces | US$ 67,54 | PCB atual |
| Standard, uma face | US$ 33,77 | Todos os SMD para a fábrica em uma face, ou parte da solda feita localmente |
| Economic, uma face | US$ 9,71 | Mesma restrição de face e capacitação confirmada pela fábrica |

Taxas publicadas para carregamento de alimentador: US$ 1,53 por código cobravelmente
classificado como Basic/Extended no Standard e US$ 3,07 por Extended no Economic.
Cada código faturado uma vez em Standard somaria **US$ 136,17** para os 89 MPNs.
Esse cenário ilustra por que padronizar peças deve preceder o reroteamento.
O total depende da classificação real de cada código, duplicação de alimentação
entre faces, montagem, peças, inspeção, PCB, frete e impostos. A tabela serve como
estimativa parcial, sem compromisso comercial.
[Taxas JLCPCB](https://jlcpcb.com/help/article/pcb-assembly-price) ·
[Capacidades](https://jlcpcb.com/capabilities/pcb-assembly-capabilities)

### Peças de maior impacto no custo

Preços unitários de varejo em USD para triagem, coletados em 26/11 em páginas
de catálogo. O cache do catálogo tem data própria e as quantidades são
indicativas. Confirmar estoque, lote, MOQ e preço no carrinho antes do pedido.

| Ref. | MPN da candidata | Qtd./placa | Referência pública |
|---|---|---:|---|
| U1 | TPA3255DDVR | 1 | DigiKey US$ 8,08 em fita. LCSC C468240 para triagem SMT. [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/TPA3255DDV/6562053) · [LCSC](https://www.lcsc.com/product-image/C468240.html?whichImg=sch) |
| L1, L2 | 7443631000 | 2 | DigiKey US$ 7,39 cada em fita cortada. [DigiKey](https://www.digikey.com/en/products/filter/fixed-inductors/71?s=N4Ig7CBcoIYE5QIwA5ECYA0IYBcmKwAcBLKNAFgAZyA2MRAXwaA) · [Mouser](https://www.mouser.com/en/ProductDetail/Wurth-Elektronik/7443631000?qs=AXuZnX5ayYRd6J0whMsp0Q%3D%3D) |
| C301, C302 | 63USC4700MEFCSN30X30 | 2 | DigiKey US$ 6,84 cada no catálogo consultado. [DigiKey](https://www.digikey.com/en/products/detail/rubycon/63USC4700MEFCSN30X30/3565552) · [Mouser](https://www.mouser.com/en/ProductDetail/Rubycon/63USC4700MEFCSN30X30?qs=T3oQrply3y%252BKYT1Q2quMkg%3D%3D) |
| K501 | G6K-2F DC12 | 1 | DigiKey US$ 5,06. O sufixo -Y usa outra distribuição de pads. [DigiKey](https://www.digikey.com/en/products/detail/omron-electronics-inc-emc-div/G6K-2F-DC12/277849) · [Mouser](https://www.mouser.com/en/ProductDetail/Omron-Electronics/G6K-2F-DC12?qs=pWf36BUtxBjB%252B4Q0WNtswQ%3D%3D) |
| START | PV6F240SS-311 | 1 | DigiKey US$ 14,84. RP3502MABLK, US$ 4,30, furo 12,7 mm, é candidato mecânico. Sem mínimo de carga qualificado para os cerca de 33 µA de J401, manter a seleção atual no orçamento. [PV6](https://www.digikey.com/en/products/detail/e-switch/PV6F240SS-311/2116209) · [RP3502](https://www.digikey.com/en/products/detail/e-switch/RP3502MABLK/280450) |

Subtotal indicativo dessas sete peças, incluindo o botão, **US$ 56,44 por
unidade**, sem desconto por lote e sem o restante do BOM. A DigiKey publica
**US$ 40** de entrega ao Brasil para pedidos diretos, com tributos e
desembaraço à parte.
[Entrega DigiKey Brasil](https://www.digikey.com.br/en/help-support/delivery-information/delivery-time-and-cost)

### Frete indicativo da JLCPCB ao Brasil

Consulta à calculadora pública em 26/11/2026, simulando peso de remessa de
0,3 e 0,5 kg. Esse cálculo é nacional e depende da cidade, modalidade, peso
faturado e valor da remessa no checkout.

| Modalidade | 0,3 kg | 0,5 kg | Trânsito publicado |
|---|---:|---:|---|
| Global Standard Direct Line | US$ 10,28 | US$ 13,47 | 16–22 dias úteis, limite de valor US$ 100 |
| FedEx Express | US$ 36,72 | US$ 36,72 | 6–10 dias úteis |
| UPS Worldwide Express Saver | US$ 37,94 | US$ 37,94 | 6–10 dias úteis |
| DHL Express | US$ 42,58 | US$ 42,58 | 4–6 dias úteis |

O PCBA atual pode ultrapassar o teto de US$ 100 da linha econômica, conforme
o número de alimentadores faturados e o valor das peças. Preço completo de
PCBA, disponibilidade do frete no CEP, usinagem e tributos ainda precisam de
cotação. Não foi obtida proposta formal da PCBWay.
[Calculadora JLCPCB](https://jlcpcb.com/shipping) ·
[Orçamento PCBWay](https://www.pcbway.com/orderonline.aspx?from=iotPI)

## Decisão de engenharia para esta rodada

Priorizar validar e cotar a placa já roteada. Nenhuma troca eletromecânica do
TPA, do filtro LC ou do bloco térmico foi aplicada. O ganho de uma face em
Standard é US$ 33,77 por lote, antes de alimentadores e montagem manual.
Fabricar o verso e soldar a frente em casa deixa 51 SMD manuais, incluindo
U1 HTSSOP-44 de passo 0,635 mm. Fabricar a frente deixa 156 SMD manuais.
Estes cenários servem de comparação de cotação. Uma montagem automática em
uma face exige novo placement e cobre, inclusive dos capacitores bootstrap
e de desacoplamento que já tiveram revisão local.

Uma troca de supervisão pode consolidar U402/U403 num TPS3808 com capacitor
CT de 180 nF. A TI especifica 0,62–1,44 s no ponto de teste, contra
0,36–0,84 s nos dois temporizadores atuais. O mínimo ainda supera o hold do
REQ-007. O máximo precisa ser aceito para a experiência de partida e o
capacitor precisa cumprir a capacitância efetiva no circuito. Isso elimina
um CI, com revisão de cobre, e deixa as proteções de entrada em operação.
Uma troca maior que retire K501 exige demonstrar o comportamento de
INPUT_A/B durante a perda de PVDD, AUX e ±15 V. Os modelos existentes
identificam violações quando se acopla o driver sem proteção.
[TPS3808, §6.6](https://www.ti.com/lit/ds/symlink/tps3808.pdf) ·
[Revisão local TPA](tpa-local-layout-review.md) ·
[Ordem de alimentação](input-power-order-study.md)

## Conferências para G1/G2

- U1 em PBTL: M1 e INPUT_C/D em GND, M2 em DVDD, A+C e B+D unidos antes de
  L1/L2. Conferência contra a tabela de modos e a Fig. 31 da TI.
- Conferidos números e funções na netlist para LM5164 DDA, LP2985 DBV,
  TPS3700 DDC, TPS3808 DBV, OPA1656 D, TMUX6219 DGK, SN74LVC1G06/07/08/14/32
  DBV e SN74LVC2G74 DCT. O pad 9 de U302 está em GND. O exame cobre pinagem
  e as ligações da captura. Land patterns, qualidade das soldas e sequência
  elétrica continuam nos critérios próprios de G1/G2.
- K501: pinagem e footprint de biblioteca congelados no projeto após mudança
  na biblioteca padrão do KiCad 10.0.8. A posição, a geometria e as nets
  permanecem. Omron K106-E1-11 p.6: bobina 1+/8−, COM 3/6, NC 2/7,
  NO 4/5, pads 1,8 × 0,8 mm, filas separadas por 7 mm, passo 2,54 mm.
- A saída a 100 W/4 Ω conduz 5 A rms/7,07 A de pico. A 150 W/4 Ω são
  6,12 A rms/8,66 A de pico no burst. Os 12,6 mm de SPK_P a 0,2 mm saem de
  L1.2 para C24 (1 nF), fora do caminho série de corrente do woofer.
  SPK_P e SPK_N têm ramos longos a 1,5 mm. Os escapes de PVDD a 0,2/0,3 mm
  perto de U1 continuam sujeitos à avaliação da distribuição de corrente e
  retorno HF na revisão global.
- A janela de PVDD comanda RESET/mute. Deve-se respeitar o limite de PVDD
  no próprio CI, inclusive em RESET. Os 49,84 V da simulação são para o
  envelope modelado até 133 V de rede e o TVS de 51 V absorve energia de picos
  sem garantir clamp a 53,5 V.
- Foram simulados seis cenários adicionais com os 10.760 µF nominais da
  PCB atual usando `run_case` de `scripts/simulate_power_d021.py`.
  A 133 VAC/0,1 A, PVDD ficou até **49,725 V**. A 108 VAC/2,6 A, o vale
  ficou em **34,043–36,333 V**. A 126,6 VAC/3,9 A, o vale ficou em
  **38,942–41,842 V**. Em cada par foram usadas dispersões de 100 µH e
  1 mH por meia-bobina. O modelo usa corrente de carga equivalente e diodos
  genéricos, sem tolerância do bulk ou transientes de rede. Ele estima a
  fonte e não mede potência, distorção ou partida do amplificador completo.
  [Resultados](../tests/reports/power-as-built-2026-11-26.json).
- DCOK aponta o viés nas entradas. A primeira energização agora exige a
  verificação do offset diferencial em J5 antes de conectar o woofer.

[Datasheet TPA3255, Tabela 1 e Fig. 31](https://www.ti.com/lit/ds/symlink/tpa3255.pdf) ·
[Datasheet G6K, p. 6](https://components.omron.com/us-en/datasheet_pdf/K106-E1.pdf) ·
[PVDD](power-d021.md) · [Energização](bringup.md)

## Pacote para concluir o pedido

`make fab` gera em `build/fab/drafts/` o PDF cotado 1:1, Gerbers/Excellon,
BOM agrupada de cotação, CPL SMD por face, BOM total, desenho de montagem e
SHA256SUMS. O arquivo `quote-bom.csv` informa quantidade por PCB e posições
manuais. O CPL conserva as rotações nativas KiCad, que devem ser confirmadas
no visualizador da montadora. Usar o mesmo desenho, quantidade e acabamento
em JLCPCB e PCBWay para que os preços sejam comparáveis.

Próximo trabalho físico é o [gabarito 1:1](../.tasks/items/MECH-002.md).
A saída de CAD permite essa etapa. As revisões globais G1/G2, validação do
estoque/CPL, cotação completa e autorização G3 continuam pendentes.
