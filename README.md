# Conversor PDF

Aplicativo desktop para Linux que reúne imagens em um único PDF, com interface gráfica em português.

## Funcionalidades

- Adicionar e remover imagens.
- Reorganizar a ordem das páginas com os botões **Subir** e **Descer**.
- Converter PNG, JPG, JPEG, BMP, WebP, TIFF e GIF (primeiro quadro de imagens animadas).
- Preservar orientação EXIF e aplicar fundo branco a imagens transparentes.
- Salvar um PDF multipágina no local escolhido.

## Instalação no Debian / Ubuntu

Se houver um pacote `.deb` publicado em [Releases](https://github.com/Frevonarkia/conversor/releases), baixe-o e abra no instalador gráfico de pacotes ou instale pelo terminal:

```bash
sudo apt install ./conversor-pdf_1.0.0_all.deb
```

O instalador registra **Conversor PDF** no menu de aplicativos. O usuário final não precisa criar um ambiente virtual: Python, Tkinter e Pillow são dependências gerenciadas pelo sistema.

> O pacote precisa ser criado e testado antes de ser publicado em Releases. O arquivo `.deb` não está automaticamente disponível no GitHub.

## Desenvolvimento no Linux

```bash
sudo apt install python3 python3-tk python3-venv
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app/gui.py
```

O `venv` é utilizado somente para desenvolver e testar a versão a partir do código-fonte. Não é necessário para abrir a versão instalada via `.deb`.

## Executar o teste

Na raiz do projeto, com o ambiente virtual ativado:

```bash
python -m pip install -r requirements-test.txt
python tests/test_pdf_engine.py
```

O teste cria imagens em uma pasta temporária e usa o PyMuPDF para conferir o número de páginas do PDF gerado.

## Criar o pacote Debian

Em uma máquina Debian/Ubuntu com `dpkg-deb` instalado:

```bash
bash packaging/criar-deb.sh
```

O script cria `releases/conversor-pdf_1.0.0_all.deb`, pronto para instalação e **testes**. Para testar:

```bash
sudo apt install ./releases/conversor-pdf_1.0.0_all.deb
```

Para desinstalar:

```bash
sudo apt remove conversor-pdf
```

## Estrutura

```text
app/gui.py                  # Interface Tkinter
app/pdf_engine.py           # Conversão de imagens
assets/conversor-pdf.svg    # Ícone do aplicativo
packaging/criar-deb.sh      # Montagem do instalador .deb
packaging/conversor-pdf     # Comando de inicialização
packaging/conversor-pdf.desktop  # Atalho do menu GNOME
requirements.txt            # Dependência para desenvolvimento
```

## Limitações

- Esta versão gera um PDF a partir de imagens. Não edita PDFs existentes.
- GIFs e TIFFs multipágina usam somente o primeiro quadro/página de cada arquivo de entrada.
- Pacote `.deb` destinado a distribuições compatíveis com os nomes das dependências Debian; não é um instalador Windows.

## Autoria

Projeto de [Frevonarkia](https://github.com/Frevonarkia).
