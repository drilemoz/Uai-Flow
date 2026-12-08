# Uai Flow 1.0.5

Pacote de ícones independente da AL Sistemas, inspirado no ColorOS 16 (OPPO), com desenho vetorial próprio. Não é um produto oficial da OPPO. Base técnica: Uai Glass 1.0.23. Não altera a instalação do Glass.

- Identificador: `alsistemas.uaiflow`; versionCode 6; minSdk 23; compileSdk/targetSdk 36; Java 17.
- 240 ícones no catálogo, 334 associações candidatas e 31 imagens adicionais para calendário dinâmico (5 componentes). O funcionamento das associações e da data depende do launcher.
- PNG RGBA 512×512, produzido a partir de SVG em 1024×1024, sem contorno externo branco.
- Catálogo pesquisável, seleção manual, diagnóstico de associações e central de atualizações com velocidade, progresso, cancelamento, nova tentativa, Wi-Fi e verificação de integridade e assinatura.
- Chrome tem ícone dedicado; o navegador genérico usa desenho inspirado no navegador do ColorOS. A loja de apps usa a linguagem visual da loja ColorOS.

## Rodada 1.0.5
40 novos ícones: 25 conversões destinadas ao diagnóstico, 10 desenhos inéditos e cinco conversões adicionais (SwiftKey, Firefox, Brave, Edge e Opera). Foram adicionados 37 componentes exatos do diagnóstico local, incluindo Magalu e PicPay, que já tinham artes. Os 200 ícones anteriores e as 31 datas permanecem intactos. Cobertura esperada do diagnóstico informado: 115 de 115; confirmar no aparelho. A biblioteca original continua com 373 ícones; a meta de 373 ícones ativos é mantida, mas 10 dos ativos são inéditos em relação à biblioteca.

## Compilar e publicar
Crie um repositório público separado, por exemplo `drilemoz/Uai-Flow`. Não envie este projeto ao repositório `drilemoz/icones` do Uai Glass. A origem de atualizações é definida pelo repositório real no GitHub Actions; fora dele, o padrão é `drilemoz/Uai-Flow`, configurável no aplicativo. Cadastre os quatro secrets de assinatura (veja RELEASE.md). O workflow Gerar APK compila, executa Lint, assina e publica um único APK na release, acompanhado de update.json. Gerar Release é uma alternativa manual na branch padrão. Não há distribuição de APK como artifact.

## Arte
`artwork/flow/` contém 271 SVGs ativos. `reference/svg/` e `reference/glass_catalog.json` preservam os 373 ícones e 31 datas do Glass para futuras conversões, sem incluir os recursos antigos no APK. `scripts/render_flow.py` produz as artes ativas com desenhos próprios e reaproveitamento de pictogramas. Dependências locais: Python 3, CairoSVG, Pillow e fonte DejaVu Sans. Execute `python scripts/render_flow.py` e `python scripts/validate.py`. O CI não precisa renderizar, pois os PNGs já estão no projeto.

Referência visual: https://www.oppo.com/in/coloros16/ (Luminous Design). Sem extração de firmware, sem assets oficiais da OPPO. A fidelidade é uma aproximação visual, não uma réplica pixel a pixel.

## Validação desta entrega
Validação estrutural de PNG/XML/SVG, scripts Bash e YAML; prévia visual inspecionada. SDK Android/Gradle não disponíveis no ambiente de edição: compilação, Lint, instalação, assinatura real, publicação e testes nos launchers pendentes.
