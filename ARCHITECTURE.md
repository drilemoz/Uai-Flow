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

Estado em 1.0.5: 240 ícones, 271 mestres Flow e 334 associações candidatas. O renderizador inclui dez pictogramas inéditos para o diagnóstico, sem alterar a biblioteca Glass. O arquivo `reference/diagnostic_1_0_4_pending.json` documenta os 37 componentes corrigidos e é utilizado no teste de regressão.
