# Uai Flow 1.0.17

Pacote de ícones independente da AL Sistemas, inspirado no ColorOS 16 (OPPO), com desenho vetorial próprio. Não é um produto oficial da OPPO. Base técnica: Uai Glass 1.0.23. Não altera a instalação do Glass.

- Identificador: `alsistemas.uaiflow`; versionCode 18; minSdk 23; compileSdk/targetSdk 36; Java 17.
- 385 ícones no catálogo, 370 associações candidatas e 31 imagens adicionais para calendário dinâmico (5 componentes). O funcionamento das associações e da data depende do launcher.
- PNG RGBA 512×512, produzido a partir de SVG em 1024×1024, sem contorno externo branco.
- Catálogo pesquisável, seleção manual, diagnóstico de associações e central de atualizações com velocidade, progresso, cancelamento, nova tentativa, Wi-Fi e verificação de integridade e assinatura.
- Chrome tem ícone dedicado; o navegador genérico usa desenho inspirado no navegador do ColorOS. A loja de apps usa a linguagem visual da loja ColorOS.

## Rodada 1.0.17 — Luminous
Décima e última rodada: 25 ícones de educação, leitura, saúde, bem-estar, produtividade e armazenamento em nuvem. 385/385 ícones distintos revisados; 360 outros ícones, inclusive ChatGPT, 31 datas e 370 associações preservados. Lista em `reference/round_1_0_17.json`. Validação estrutural; compilação Android, Lint e testes no launcher pendentes.

## Rodada 1.0.16 — Luminous
Nona rodada: 36 ícones de viagens, meteorologia e navegação, quatro educacionais e novo desenho do ChatGPT (balão luminoso com estrela, sem o nó anterior). 360/385 revisados; 41 recursos alterados, 344 outros ícones, 31 datas e 370 associações preservados. Lista em `reference/round_1_0_16.json`.

## Rodada 1.0.15 — Luminous
Oitava rodada: 40 composições de Samsung, Xiaomi, energia solar, eletrônica, casa inteligente, telecomunicações, desenvolvimento e Strava. 320/385 revisados, 345 outros ícones, 31 datas e 370 associações preservados. Lista em `reference/round_1_0_15.json`.

## Rodada 1.0.14 — Luminous
Sétima rodada: 40 novas composições de IA, edição, ferramentas Android e Samsung. 280/385 revisados. 345 outros ícones, 31 datas e 370 associações preservados. Lista em `reference/round_1_0_14.json`.

## Rodada 1.0.13 — Luminous
Sexta rodada: 40 novas composições vetoriais de Motorola, utilitários, navegadores, mídia e diagnóstico. 240/385 revisados. Business Suite e Meta AI já revisados foram substituídos por Dimo e Podcasts. 345 outros ícones, 31 datas e 370 associações preservados. Lista em `reference/round_1_0_13.json`.

## Rodada 1.0.12 — Luminous
Quinta rodada: 40 ícones de jogos e aplicativos brasileiros. 200/385 revisados; 36 composições novas e quatro símbolos de jogos herdados com novo acabamento (PUBG Mobile, Call of Duty Mobile, Clash Royale, Clash of Clans). 345 ícones anteriores, 31 datas e 370 associações preservados. Lista em `reference/round_1_0_12.json`.

## Rodada 1.0.11 — Luminous
Quarta rodada: 40 ícones de produtividade, ferramentas, compras e serviços, incluindo Obsidian. 160/385 recursos revisados; 345 ícones, 31 variantes do calendário e 370 associações preservados em relação à versão anterior. Pictogramas próprios; GitHub usa símbolo herdado com composição nova. Lista em `reference/round_1_0_11.json`.

## Rodada 1.0.10 — Luminous
Terceira rodada: 40 ícones de bancos, pagamentos e mídia; 120/385 ícones revisados. Inclui Nubank, Mercado Pago e Binance; Dimo e Podcasts ficam para uma rodada posterior. Composições vetoriais próprias, com símbolos herdados em Paramount+ e Binance. Margens, associações e 31 datas preservadas. Lista em `reference/round_1_0_10.json`.

## Rodada 1.0.9 — Luminous
Segunda fase: 40 ícones de Google, comunicação e AL Sistemas, incluindo Business Suite e Meta AI. Pictogramas próprios em camadas, sem borda externa. 80/385 ícones revisados no total; 31 datas e 370 associações preservadas. Lista em `reference/round_1_0_9.json`.

## Rodada 1.0.8 — Luminous
Primeira fase de diferenciação do Glass: 40 ícones prioritários e 31 variantes do calendário. Novo módulo `scripts/flow_luminous.py`, com formas e composição próprias, luz interna e profundidade por camadas. TikTok e ChatGPT mantêm símbolos herdados por reconhecimento, com composição nova. Margens de 20 px e resolução de 512 px preservadas. Fallback estático do calendário sem número fixo; data real depende de suporte do launcher. Catálogo, associações, identidade Android, atualizador e workflows preservados. Lista em `reference/round_1_0_8.json`. Referência estética, sem pretensão de réplica exata: https://www.oppo.com/in/coloros16/.

## Rodada 1.0.7
Conversão dos 105 ícones restantes do Glass. Todos os 373 mestres de catálogo têm equivalente Flow, além de 12 exclusivos. 16 associações candidatas herdadas para 13 ícones, sem colisões; 92 novos ícones para seleção manual. Os 280 recursos anteriores e as 31 datas permanecem intactos. Próxima fase: identidade visual mais distinta do Glass. Lista completa em reference/round_1_0_7.json.

## Compilar e publicar
Crie um repositório público separado, por exemplo `drilemoz/Uai-Flow`. Não envie este projeto ao repositório `drilemoz/icones` do Uai Glass. A origem de atualizações é definida pelo repositório real no GitHub Actions; fora dele, o padrão é `drilemoz/Uai-Flow`, configurável no aplicativo. Cadastre os quatro secrets de assinatura (veja RELEASE.md). O workflow Gerar APK compila, executa Lint, assina e publica um único APK na release, acompanhado de update.json. Gerar Release é uma alternativa manual na branch padrão. Não há distribuição de APK como artifact.

## Arte
`artwork/flow/` contém 416 SVGs ativos. `reference/svg/` e `reference/glass_catalog.json` preservam os 373 ícones e 31 datas do Glass como referência para revisão visual, sem incluir os recursos antigos no APK. `scripts/render_flow.py` produz as artes ativas com desenhos próprios e reaproveitamento de pictogramas. Dependências locais: Python 3, CairoSVG, Pillow e fonte DejaVu Sans. Execute `python scripts/render_flow.py` e `python scripts/validate.py`. O CI não precisa renderizar, pois os PNGs já estão no projeto.

Referência visual: https://www.oppo.com/in/coloros16/ (Luminous Design). Sem extração de firmware, sem assets oficiais da OPPO. A fidelidade é uma aproximação visual, não uma réplica pixel a pixel.

## Validação desta entrega
Validação estrutural de PNG/XML/SVG, scripts Bash e YAML; prévia visual inspecionada. SDK Android/Gradle não disponíveis no ambiente de edição: compilação, Lint, instalação, assinatura real, publicação e testes nos launchers pendentes.
