# Release Uai Flow

Crie um novo repositório público, por exemplo `drilemoz/Uai-Flow`. O workflow detecta o nome real automaticamente. Não use `drilemoz/icones`.

Em Settings → Secrets and variables → Actions, configure:
- `ANDROID_KEYSTORE_BASE64`
- `ANDROID_KEYSTORE_PASSWORD`
- `ANDROID_KEY_ALIAS`
- `ANDROID_KEY_PASSWORD`

Use a chave exclusiva do Flow já gerada e cadastrada. Não gere uma nova chave para atualizar uma instalação existente. Se os secrets estiverem ausentes, a assinatura e a publicação falharão; não há fallback debug. Não é necessário token adicional.

Gerar APK e Gerar Release usam o mesmo caminho de assinatura, publicando na branch padrão `UaiFlow-1.0.13.apk` e `update.json` na release v1.0.13. O aplicativo usa `releases/latest/download/update.json` e valida pacote, versão, tamanho, hash e assinatura antes de instalar. Os relatórios Lint podem ser exportados como artifacts, mas o APK não é duplicado.

Build real e publicação ainda pendentes; verifique as etapas de CI antes de distribuir.
