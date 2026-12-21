#!/usr/bin/env python3
"""Confere se cada arquivo do catalog.json existe e tem o tamanho e o SHA-256 declarados.

Também recusa caminhos fora de packs/ e tipos de arquivo executáveis: o app só baixa
modelos e dados declarativos (nunca código).
"""
import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ALLOWED_EXT = {".task", ".tflite", ".json", ".png", ".webp", ".ogg", ".txt"}
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,39}$")
ENGINES = {"forest-trail", "neon-arena", "black-gun", "block-world", "mini"}


def check_game(pack: dict, root: pathlib.Path) -> None:
    """Pacote de jogo: game.json declarativo que o motor do app lê (nada executável)."""
    pid = pack["id"]
    files = {f["path"] for f in pack["files"]}
    manifest_path = f"packs/{pid}/game.json"
    if manifest_path not in files:
        fail(f"{pid}: falta {manifest_path}")
    m = json.loads((root / manifest_path).read_text(encoding="utf-8"))
    if m.get("format") != 1:
        fail(f"{pid}: game.json format precisa ser 1")
    if "game-" + str(m.get("id")) != pid:
        fail(f"{pid}: id do game.json ({m.get('id')}) não bate")
    if m.get("version") != pack["version"]:
        fail(f"{pid}: version do game.json diferente do catálogo")
    if m.get("engine") not in ENGINES:
        fail(f"{pid}: engine desconhecido: {m.get('engine')}")
    how = m.get("howToPlay")
    if not isinstance(how, list) or not how or not all(isinstance(x, str) and x for x in how):
        fail(f"{pid}: howToPlay precisa ser lista de textos")
    for asset in m.get("assets", []):
        if f"packs/{pid}/{asset}" not in files:
            fail(f"{pid}: asset {asset} não está nos arquivos do pacote")


def fail(msg: str) -> None:
    print(f"ERRO: {msg}")
    sys.exit(1)


def main() -> None:
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    if catalog.get("format") != 1:
        fail("format precisa ser 1")
    seen = set()
    listed = set()
    for pack in catalog.get("packs", []):
        pid = pack.get("id", "")
        if not ID_RE.match(pid):
            fail(f"id inválido: {pid!r}")
        if pid in seen:
            fail(f"id repetido: {pid}")
        seen.add(pid)
        if not isinstance(pack.get("version"), int) or pack["version"] < 1:
            fail(f"{pid}: version precisa ser inteiro >= 1")
        if not pack.get("files"):
            fail(f"{pid}: sem arquivos")
        for f in pack["files"]:
            rel = f.get("path", "")
            if not rel.startswith(f"packs/{pid}/") or ".." in rel.split("/"):
                fail(f"{pid}: caminho fora de packs/{pid}/: {rel}")
            if pathlib.PurePosixPath(rel).suffix.lower() not in ALLOWED_EXT:
                fail(f"{pid}: tipo de arquivo não permitido: {rel}")
            path = ROOT / rel
            if not path.is_file():
                fail(f"{pid}: arquivo não existe: {rel}")
            data = path.read_bytes()
            if len(data) != f.get("bytes"):
                fail(f"{rel}: tamanho {len(data)} != {f.get('bytes')}")
            digest = hashlib.sha256(data).hexdigest()
            if digest != f.get("sha256"):
                fail(f"{rel}: sha256 {digest} != {f.get('sha256')}")
            listed.add(rel)
            print(f"ok  {rel}  {len(data)} bytes")
        if pack.get("kind") == "game":
            check_game(pack, ROOT)
    extra = sorted(
        str(p.relative_to(ROOT)) for p in (ROOT / "packs").rglob("*") if p.is_file()
    )
    extra = [p for p in extra if p not in listed]
    if extra:
        fail("arquivos em packs/ fora do catálogo: " + ", ".join(extra))
    print(f"{len(seen)} pacote(s) conferido(s).")


if __name__ == "__main__":
    main()
