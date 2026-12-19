# Segurança

Este repositório guarda **somente conteúdo** que o app Vr-Display baixa sob demanda:
modelos e dados declarativos. Não há código executável para o app aqui.

- O app só aceita um arquivo se o tamanho **e** o SHA-256 baterem com a lista gravada no
  próprio APK. Um arquivo trocado aqui (por invasão ou engano) é recusado no celular.
- `tools/verify_catalog.py` roda a cada push (workflow "Conferir pacotes") e falha se algum
  arquivo divergir do `catalog.json`, estiver fora de `packs/<id>/` ou for de tipo não permitido.
- Nenhum segredo (chave, token, senha) deve ser colocado aqui: o repositório é público.

## Como avisar sobre uma falha
Use "Security → Report a vulnerability" neste repositório (envio privado) ou fale com o dono
(Baltdh). Não abra issue pública com detalhes de ataque.
