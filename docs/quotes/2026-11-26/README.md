# Cotação PS28 de 26/11/2026

Referência da PCB `3a3d7a5fdf4e`, para cinco placas fabricadas e duas montadas.
Os preços, estoques e descontos são de uma rodada de cotação. A aprovação
de compra e fabricação segue em [FAB-001](../../../.tasks/items/FAB-001.md).

- [Relatório atualizado](delivery/PS28-relatorio-atualizado.pdf) e [planilha editável](delivery/PS28-cotacao-atualizada.xlsx)
- [Auditoria por posição](jlcpcb-auditoria-bom-portal.csv), [consulta ao catálogo](catalog-2pcs.csv) e [candidatos a substituição](delivery/alternativas.csv)
- [Gerbers](upload/PS28-gerbers-3a3d7a5-quote.zip), [BOM JLCPCB](upload/PS28-BOM-JLCPCB.csv), [BOM PCBWay](upload/PS28-BOM-PCBWay.csv) e [CPL](upload/PS28-CPL.csv)
- [Hashes do pacote de cotação](upload/SHA256SUMS)

A [revisão de custo](../../production-cost-review.md#cotação-online-da-placa-atual)
registra os valores observados, as premissas fiscais e as pendências para montagem
completa. Em `delivery/`, as versões iniciais dos documentos servem de base ao
relatório e à planilha atualizados. Os scripts `build_report.py` e
`update_live_quote.py` geram os documentos a partir dos CSVs deste diretório.
