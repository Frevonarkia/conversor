# Conversor PDF

Fiz este aplicativo pra juntar várias imagens em um único PDF no Linux. Ele tem interface em português e abre pelo menu de aplicativos depois de instalado.

## Como instalar no Debian ou Ubuntu

Abra a [pré-release Conversor PDF 1.0.0](https://github.com/Frevonarkia/conversor/releases/tag/V1.0.0) e baixe `conversor-pdf_1.0.0_all.deb` na seção **Assets**. Essa é a primeira versão disponível pra teste. Você também pode [gerar o pacote a partir do código](#como-gerar-o-pacote-deb).

Com o `.deb` em mãos, abra um terminal na pasta onde salvou o arquivo e rode:

```bash
sudo apt install ./conversor-pdf_1.0.0_all.deb
```

O `./` indica que o arquivo está na pasta atual. O APT instala as dependências que estiverem faltando. Depois, procure **Conversor PDF** no menu de aplicativos. Pra usar a versão instalada, basta abrir o app pelo menu. O ambiente virtual é usado no desenvolvimento.

## Como usar

1. Clique em **Adicionar imagens** e escolha os arquivos.
2. Use **Subir** e **Descer** pra ajustar a ordem das páginas. **Remover** tira da lista as imagens selecionadas, e **Limpar** esvazia a lista. Os arquivos originais continuam no disco.
3. Clique em **Gerar PDF**, escolha onde salvar e confirme.

O app aceita PNG, JPG, JPEG, BMP, WebP, TIFF e GIF. Ele respeita a orientação registrada nas fotos e coloca fundo branco nas áreas transparentes.

## Limitações desta versão

- O app cria PDFs a partir de imagens. A edição de PDFs existentes é uma possibilidade pra uma versão futura.
- Em GIFs animados e TIFFs com várias páginas, só o primeiro quadro ou página entra no PDF.
- O instalador `.deb` é voltado pra Debian, Ubuntu e sistemas compatíveis com as dependências do pacote. A versão atual é para Linux.

## Como gerar o pacote .deb

No Debian ou Ubuntu, baixe o código pelo botão **Code → Download ZIP** do GitHub e extraia o arquivo. Abra um terminal na pasta extraída, onde está este README, e rode:

```bash
bash packaging/criar-deb.sh
```

O script usa o `dpkg-deb` pra criar `releases/conversor-pdf_1.0.0_all.deb`. Pra instalar o pacote a partir da pasta do projeto, rode:

```bash
sudo apt install ./releases/conversor-pdf_1.0.0_all.deb
```

Pra desinstalar o app, use `sudo apt remove conversor-pdf`.

## Como rodar pelo código

Pra mexer no projeto e abrir a janela sem gerar um pacote novo a cada mudança, instale o Python, o Tkinter e o suporte a ambientes virtuais:

```bash
sudo apt install python3 python3-tk python3-venv
```

Na pasta do projeto, crie e ative o ambiente virtual. Em seguida, instale as dependências e abra o app:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app/gui.py
```

O Pillow, declarado em `requirements.txt`, é a biblioteca que o app usa pra ler as imagens e gerar o PDF.

### Como rodar o teste

Com o ambiente virtual ativo e o terminal na pasta do projeto, rode:

```bash
python -m pip install -r requirements-test.txt
python tests/test_pdf_engine.py
```

O teste cria duas imagens temporárias, gera um PDF e usa o PyMuPDF pra conferir se ele tem duas páginas.

## Onde fica cada parte

| Caminho | O que tem ali |
| --- | --- |
| `app/gui.py` | A janela, os botões e a lista de imagens. |
| `app/pdf_engine.py` | A conversão das imagens em PDF. |
| `assets/` | O ícone do aplicativo. |
| `packaging/` | O script que monta o `.deb`, o lançador e o atalho do menu. |
| `tests/` | O teste de conversão. |
| `releases/` | A pasta criada pelo script pra guardar o `.deb` local. |

Projeto de [Frevonarkia](https://github.com/Frevonarkia).
