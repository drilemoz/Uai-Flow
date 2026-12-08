# Continuidade do Uai Flow

- Base atual 1.0.17 (versionCode 18); próxima 1.0.18 (versionCode 19). Incremente ambos a cada nova entrega e atualize documentação.
- Preserve `alsistemas.uaiflow`, SDK 36, minSdk 23 e chave de assinatura permanente. Não use o repositório do Uai Glass.
- Mantenha a estética ColorOS 16 com desenhos próprios, gradientes suaves, símbolos nítidos, cantos arredondados, sem halo branco externo. Não use recortes de imagens ou firmware.
- Reaproveite `reference/glass_catalog.json` e `reference/svg/` para converter novas artes, evitando duplicatas. Adicione ao catálogo ativo somente os ícones efetivamente convertidos. Associações candidatas devem ser confirmadas por diagnóstico real; seleção manual quando não houver componente comprovado.
- Preserve calendário dinâmico, diagnóstico e atualizador. Valide PNG/XML/SVG, scripts, metadados, integridade ZIP; tente compilação e Lint quando houver SDK.
- Entregue ZIP completo, prévia e pendências. Não inclua secrets, keystore ou APK debug.

- O diagnóstico de 1.0.4 está registrado em `reference/diagnostic_1_0_4_pending.json`; mantenha a regressão dos 37 componentes corrigidos. 10 pictogramas próprios adicionais não dependem da biblioteca Glass.

- Biblioteca Glass integralmente convertida: 373 referências + 12 ícones exclusivos (385 ativos). Próxima fase: diferenciar visualmente o Flow sem mudar associações, identidade ou assinatura.

- Fase Luminous: 385/385 ícones revisados e 31 variantes da agenda. Use `scripts/render_flow.py` e os módulos Luminous; não volte a usar contorno externo. Fase concluída; priorize validação no aparelho e correções de qualidade ou associações conforme diagnóstico. ChatGPT recebeu símbolo exclusivo (balão com estrela) em 1.0.16, sem dupla contagem. Preserve margens e dimensões.
