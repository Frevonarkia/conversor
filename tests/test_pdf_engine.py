"""Teste simples com imagens criadas em memória; requer Pillow."""
import tempfile
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))
from PIL import Image
from pdf_engine import converter_para_pdf

with tempfile.TemporaryDirectory() as pasta:
    a, b, pdf = (Path(pasta) / nome for nome in ("a.png", "b.png", "saida.pdf"))
    Image.new("RGBA", (100, 80), (255, 0, 0, 110)).save(a)
    Image.new("RGB", (100, 80), "blue").save(b)
    converter_para_pdf([str(a), str(b)], str(pdf))
    assert pdf.is_file() and pdf.stat().st_size > 500
    import pymupdf
    with pymupdf.open(pdf) as resultado:
        assert len(resultado) == 2
    print("Teste OK: PDF com duas páginas gerado corretamente.")
