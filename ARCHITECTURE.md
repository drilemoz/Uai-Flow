# Arquitetura

Aplicativo Android nativo Java, derivado da versão Uai Glass 1.0.23. Namespace, applicationId e classes em `alsistemas.uaiflow`. O aplicativo é independente do Glass.

- `MainActivity.java`: catálogo, pesquisa, seletor, prévias de data atual, diagnóstico de componentes.
- `UpdateCenter.java`: metadados de GitHub Releases, DownloadManager, progresso, cancelamento, verificação de SHA-256, pacote e certificado; confirmação de instalação pelo Android.
- `assets/catalog.json`: fonte do catálogo ativo; `assets/appfilter.xml`, `assets/drawable.xml`, `res/xml/` e `res/values/icon_pack.xml` devem permanecer sincronizados.
- `res/drawable-nodpi`: PNG de 512 px sem reescala automática por densidade.
- `artwork/flow`: SVGs ativos (prefixo `flow_`). `reference/`: mestres Glass originais para conversão incremental, fora de app/src/main.
- `scripts/render_flow.py`: renderizador; desenhos de sistema específicos e símbolos herdados com tratamento visual Flow. Não altera associações.
- `scripts/validate.py`: consistência do catálogo, PNGs, XMLs, calendário, temas Android e biblioteca de referência.
- `.github/workflows`: build com SDK 36 e publicação do APK único, sem artifact instalável. Scripts de assinatura e metadados usam nome e pacote Flow.

Estado em 1.0.7: 385 ícones, 416 mestres Flow e 370 associações candidatas. Todos os 373 itens Glass possuem equivalente Flow; 12 recursos adicionais são exclusivos. O renderizador inclui dez pictogramas inéditos para o diagnóstico, sem alterar a biblioteca Glass. O arquivo `reference/diagnostic_1_0_4_pending.json` documenta os 37 componentes corrigidos e é utilizado no teste de regressão.

Estado em 1.0.8: 385 ícones, 416 mestres e 370 associações. `scripts/flow_luminous.py` fornece desenhos prioritários e `render_flow.py` os integra mantendo os demais inalterados. Fallback estático do calendário não mostra uma data incorreta; as 31 variantes permanecem disponíveis. A seleção da data no Sentinela depende da implementação do launcher.

Estado em 1.0.9: 385 ícones, 416 mestres e 370 associações. `scripts/flow_luminous_round2.py` fornece 40 novos desenhos, integrados ao renderizador compartilhado. 80 ícones refinados acumulados.

Estado em 1.0.10: 385 ícones, 416 mestres e 370 associações. `scripts/flow_luminous_round3.py` integra 40 composições financeiras e de mídia. 120 ícones refinados acumulados.

Estado em 1.0.11: 385 ícones, 416 mestres e 370 associações. `scripts/flow_luminous_round4.py` adiciona 40 composições à cadeia do renderizador. 160 ícones revisados acumulados.

Estado em 1.0.12: 385 ícones, 416 mestres e 370 associações. `scripts/flow_luminous_round5.py` adiciona 40 composições de jogos e serviços brasileiros à cadeia de renderização; 200 ícones revisados acumulados.

Estado em 1.0.13: 385 ícones, 416 mestres e 370 associações. `scripts/flow_luminous_round6.py` adiciona 40 composições à cadeia de renderização; 240 ícones revisados acumulados.

Estado em 1.0.14: 385 ícones, 416 mestres e 370 associações. `scripts/flow_luminous_round7.py` adiciona 40 composições à cadeia de renderização; 280 ícones revisados acumulados.

Estado em 1.0.15: 385 ícones, 416 mestres e 370 associações. `scripts/flow_luminous_round8.py` integra 40 composições; 320 ícones revisados acumulados.

Estado em 1.0.16: 385 ícones, 416 mestres, 370 associações. `scripts/flow_luminous_round9.py` integra 40 novas composições e revisita ChatGPT; 360 ícones distintos revisados. O novo módulo tem prioridade no renderizador para substituir o antigo pictograma ChatGPT.

Estado em 1.0.17: 385 ícones, 416 mestres, 370 associações. `scripts/flow_luminous_round10.py` integra 25 composições finais. 385/385 ícones distintos revisados; ChatGPT da 1.0.16 preservado.
