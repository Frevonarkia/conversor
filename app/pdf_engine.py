"""Conversão de imagens em PDF; não depende da interface gráfica."""
from contextlib import ExitStack
from pathlib import Path
from PIL import Image, ImageOps


def converter_para_pdf(arquivos: list[str], destino: str) -> None:
    """Cria um PDF multipágina a partir das imagens na ordem recebida.

    Imagens transparentes recebem fundo branco e a orientação EXIF é aplicada.
    """
    if not arquivos:
        raise ValueError("Escolha pelo menos uma imagem.")

    destino_path = Path(destino).expanduser()
    destino_path.parent.mkdir(parents=True, exist_ok=True)

    with ExitStack() as stack:
        paginas = []
        for caminho in arquivos:
            original = stack.enter_context(Image.open(caminho))
            original.seek(0)  # Primeira página de GIF/TIFF animado ou multipágina.
            orientada = ImageOps.exif_transpose(original)
            if orientada.mode in ("RGBA", "LA") or "transparency" in orientada.info:
                rgba = orientada.convert("RGBA")
                fundo = Image.new("RGB", rgba.size, "white")
                fundo.paste(rgba, mask=rgba.getchannel("A"))
                pagina = fundo
            else:
                pagina = orientada.convert("RGB")
            paginas.append(pagina)

        try:
            paginas[0].save(
                destino_path,
                "PDF",
                save_all=True,
                append_images=paginas[1:],
                resolution=100.0,
            )
        finally:
            for pagina in paginas:
                pagina.close()
