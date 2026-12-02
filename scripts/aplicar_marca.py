#!/usr/bin/env python3
"""Aplica a marca Compu Livre Acesso ao codigo-fonte do RustDesk.

Uso: python aplicar_marca.py <pasta-do-rustdesk> <pasta-marca>

A pasta-marca precisa ter logo.png (cabecalho) e, opcionalmente, icone.png
(simbolo quadrado usado nos icones; ideal 256 px ou mais).
As configuracoes (nome, servidor, chave) ficam em marca/marca.json.
"""
import json
import sys
from pathlib import Path

from PIL import Image


def substituir(arquivo: Path, antigo: str, novo: str) -> None:
    texto = arquivo.read_text(encoding="utf-8")
    if antigo not in texto:
        sys.exit(f"ERRO: texto esperado nao encontrado em {arquivo}: {antigo!r}")
    arquivo.write_text(texto.replace(antigo, novo), encoding="utf-8")
    print(f"ok  {arquivo}")


def quadrado(img: Image.Image) -> Image.Image:
    img = img.convert("RGBA")
    lado = max(img.size)
    tela = Image.new("RGBA", (lado, lado), (0, 0, 0, 0))
    tela.paste(img, ((lado - img.width) // 2, (lado - img.height) // 2), img)
    return tela


def main() -> None:
    rd = Path(sys.argv[1]).resolve()
    marca = Path(sys.argv[2]).resolve()
    cfg = json.loads((marca / "marca.json").read_text(encoding="utf-8"))

    nome_interno = cfg["nome_interno"]  # sem espacos: vira nome do servico e do .exe
    nome_exibicao = cfg["nome_exibicao"]
    empresa = cfg["empresa"]
    servidor = cfg["servidor"]
    chave = cfg["chave_publica"]

    # 1. Nome do app, servidor e chave embutidos
    config_rs = rd / "libs/hbb_common/src/config.rs"
    substituir(config_rs,
               'pub static ref APP_NAME: RwLock<String> = RwLock::new("RustDesk".to_owned());',
               f'pub static ref APP_NAME: RwLock<String> = RwLock::new("{nome_interno}".to_owned());')
    substituir(config_rs,
               'pub const RENDEZVOUS_SERVERS: &[&str] = &["rs-ny.rustdesk.com"];',
               f'pub const RENDEZVOUS_SERVERS: &[&str] = &["{servidor}"];')
    substituir(config_rs,
               'pub const RS_PUB_KEY: &str = "OeVuKk5nlHiXp+APNn0Y3pC1Iwpwn44JGqrQCsWqmBw=";',
               f'pub const RS_PUB_KEY: &str = "{chave}";')

    # 2. Janela do Windows e propriedades do .exe
    substituir(rd / "flutter/windows/runner/main.cpp",
               'std::wstring app_name = L"RustDesk";',
               f'std::wstring app_name = L"{nome_interno}";')
    rc = rd / "flutter/windows/runner/Runner.rc"
    substituir(rc, 'VALUE "CompanyName", "Purslane Tech Pte. Ltd." "\\0"',
               f'VALUE "CompanyName", "{empresa}" "\\0"')
    substituir(rc, 'VALUE "FileDescription", "RustDesk Remote Desktop" "\\0"',
               f'VALUE "FileDescription", "{nome_exibicao}" "\\0"')
    substituir(rc, 'VALUE "ProductName", "RustDesk" "\\0"',
               f'VALUE "ProductName", "{nome_exibicao}" "\\0"')
    texto = rc.read_text(encoding="utf-8")
    inicio = texto.index('VALUE "LegalCopyright"')
    fim = texto.index("\n", inicio)
    rc.write_text(texto[:inicio]
                  + f'VALUE "LegalCopyright", "{empresa} - baseado no RustDesk (AGPL-3.0)" "\\0"'
                  + texto[fim:], encoding="utf-8")

    # 3. Icones e logo
    logo = Image.open(marca / "logo.png")
    # icone.png (simbolo recortado) tem prioridade; senao usa o logo inteiro
    arq_icone = marca / "icone.png"
    icone = quadrado(Image.open(arq_icone) if arq_icone.exists() else logo)
    icone = icone.resize((256, 256), Image.LANCZOS)
    tamanhos = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    for destino in ["res/icon.ico", "res/tray-icon.ico",
                    "flutter/windows/runner/resources/app_icon.ico"]:
        icone.save(rd / destino, format="ICO", sizes=tamanhos)
        print(f"ok  {destino}")
    icone.resize((256, 256), Image.LANCZOS).save(rd / "res/icon.png")
    icone.resize((256, 256), Image.LANCZOS).save(rd / "flutter/assets/icon.png")
    # Logo do topo da tela principal (max 300x60 na interface)
    logo_topo = logo.convert("RGBA")
    logo_topo.thumbnail((600, 120), Image.LANCZOS)
    logo_topo.save(rd / "flutter/assets/logo.png")
    print("ok  icones e logo")


if __name__ == "__main__":
    main()
