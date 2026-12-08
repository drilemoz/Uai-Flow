# Release Uai Flow

Crie um novo repositório público, por exemplo `drilemoz/uaiflow`. O workflow detecta o nome real automaticamente. Não use `drilemoz/icones`.

Em Settings → Secrets and variables → Actions, configure:
- `ANDROID_KEYSTORE_BASE64`
- `ANDROID_KEYSTORE_PASSWORD`
- `ANDROID_KEY_ALIAS`
- `ANDROID_KEY_PASSWORD`

Recomendação: chave exclusiva para o Flow, criada em ambiente confiável via `bash scripts/criar-secrets.sh`. O script grava `~/.uaiflow-signing/secrets.txt` e `uaiflow-release.p12`; não envie ao Git. Também é tecnicamente possível usar a chave permanente do Glass (copiando os mesmos quatro valores para o repositório novo), porque o applicationId é diferente. Escolha uma vez e preserve a chave em todas as versões do Flow. Não é necessário token adicional.

Gerar APK e Gerar Release usam o mesmo caminho de assinatura, publicando na branch padrão `UaiFlow-1.0.0.apk` e `update.json` na release v1.0.0. O aplicativo usa `releases/latest/download/update.json` e valida pacote, versão, tamanho, hash e assinatura antes de instalar. Os relatórios Lint podem ser exportados como artifacts, mas o APK não é duplicado.

Build real e publicação ainda pendentes; verifique as etapas de CI antes de distribuir.
