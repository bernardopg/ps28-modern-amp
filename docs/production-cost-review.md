# Revisão de custo e preparação do pedido — 2026-11-26

Objetivo: uma unidade funcional com a PCB principal nova. Comparar inicialmente
duas unidades montadas (uma reserva), com alternativas de lote conforme MOQ da
fábrica. Preamp/limiter, T1 com retificação CT, woofer, gabinete, dissipador e
furação da PCB OEM são a base. O proprietário autorizou considerar mudanças no
painel se reduzirem o custo. A autorização não libera fabricação ou energização.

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
