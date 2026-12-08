# Continuidade do Uai Flow

- Base atual 1.0.4 (versionCode 5); próxima 1.0.5 (versionCode 6). Incremente ambos a cada nova entrega e atualize documentação.
- Preserve `alsistemas.uaiflow`, SDK 36, minSdk 23 e chave de assinatura permanente. Não use o repositório do Uai Glass.
- Mantenha a estética ColorOS 16 com desenhos próprios, gradientes suaves, símbolos nítidos, cantos arredondados, sem halo branco externo. Não use recortes de imagens ou firmware.
- Reaproveite `reference/glass_catalog.json` e `reference/svg/` para converter novas artes, evitando duplicatas. Adicione ao catálogo ativo somente os ícones efetivamente convertidos. Associações candidatas devem ser confirmadas por diagnóstico real; seleção manual quando não houver componente comprovado.
- Preserve calendário dinâmico, diagnóstico e atualizador. Valide PNG/XML/SVG, scripts, metadados, integridade ZIP; tente compilação e Lint quando houver SDK.
- Entregue ZIP completo, prévia e pendências. Não inclua secrets, keystore ou APK debug.
