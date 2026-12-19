# VisionGamesETC

Conteúdo que o app **Vr-Display** baixa só quando a pessoa precisa, para o APK ficar menor.
O app vem com o essencial (rastreio de mãos leve, jogos); o resto fica aqui e é baixado
pela aba **Biblioteca → Conteúdo para baixar** do app.

## Pacotes

| id | O que é | Tamanho |
|---|---|---|
| `hand-full` | Rastreio de mãos preciso (modelo completo do MediaPipe) | 7,5 MB |
| `face` | Avatar pela foto (modelo de rosto do MediaPipe) | 3,6 MB |

## Como funciona
1. `catalog.json` lista os pacotes: id, versão, arquivos, tamanho em bytes e SHA-256.
2. O app baixa de `https://raw.githubusercontent.com/Baltdh/VisionGamesETC/main/<path>`
   para um arquivo temporário. Ele só aceita o arquivo se tamanho e SHA-256 baterem com a
   lista **gravada no APK**, e então o move para a pasta privada do app.
3. A pessoa pode remover o pacote a qualquer momento para liberar espaço.

## Regras para adicionar um pacote
- Somente conteúdo **declarativo**: modelos (`.task`, `.tflite`), dados (`.json`),
  imagens (`.png`, `.webp`), sons (`.ogg`), texto. **Nunca** `.dex`, `.so`, `.apk`, `.jar` ou scripts:
  o app não executa código baixado (regra de segurança e política da Play Store).
- Cada pacote fica em `packs/<id>/`, com `id` em minúsculas e hífens.
- Rode `python3 tools/verify_catalog.py` antes do push. O CI roda o mesmo script.
- Para o app aceitar um pacote novo ou uma versão nova, os bytes e o SHA-256 também precisam
  entrar em `ContentPacks.kt` no Vr-Display, e sair numa versão nova do APK. Assim nada muda
  no celular de ninguém sem uma atualização do app.
- Arquivos acima de 50 MB: dividir em partes ou usar GitHub Releases (combinar antes).

## Licenças
Os modelos MediaPipe são do Google, sob Apache 2.0: veja `LICENSES/NOTICE-MEDIAPIPE.md` e
`LICENSES/Apache-2.0.txt`.
