#!/usr/bin/env bash
set -euo pipefail

# Sempre resolve o diretório de origem com base neste script.
RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VERSAO="1.0.0"
ARQUITETURA="all" # O pacote contém código Python, sem binários dependentes da CPU.
PASTA="${RAIZ}/.pacote/conversor-pdf_${VERSAO}_${ARQUITETURA}"
SAIDA="${RAIZ}/releases/conversor-pdf_${VERSAO}_${ARQUITETURA}.deb"

rm -rf "${RAIZ}/.pacote"
mkdir -p "${PASTA}/DEBIAN" "${PASTA}/usr/share/conversor-pdf" \
  "${PASTA}/usr/bin" "${PASTA}/usr/share/applications" \
  "${PASTA}/usr/share/icons/hicolor/scalable/apps" "${RAIZ}/releases"

install -m 644 "${RAIZ}/app/gui.py" "${PASTA}/usr/share/conversor-pdf/gui.py"
install -m 644 "${RAIZ}/app/pdf_engine.py" "${PASTA}/usr/share/conversor-pdf/pdf_engine.py"
install -m 755 "${RAIZ}/packaging/conversor-pdf" "${PASTA}/usr/bin/conversor-pdf"
install -m 644 "${RAIZ}/packaging/conversor-pdf.desktop" "${PASTA}/usr/share/applications/conversor-pdf.desktop"
install -m 644 "${RAIZ}/assets/conversor-pdf.svg" "${PASTA}/usr/share/icons/hicolor/scalable/apps/conversor-pdf.svg"

cat > "${PASTA}/DEBIAN/control" <<'CONTROL'
Package: conversor-pdf
Version: 1.0.0
Section: graphics
Priority: optional
Architecture: all
Maintainer: Frevonarkia <noreply@github.com>
Depends: python3, python3-tk, python3-pil
Description: Conversor de imagens para PDF
 Aplicativo desktop para organizar imagens e gerar arquivos PDF.
CONTROL

chmod 0755 "${PASTA}/DEBIAN"; chmod g-s "${PASTA}/DEBIAN"
dpkg-deb --root-owner-group --build "${PASTA}" "${SAIDA}"
echo "Pacote gerado: ${SAIDA}"
