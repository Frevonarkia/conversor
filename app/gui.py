"""Interface gráfica Tkinter do Conversor PDF."""
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from pdf_engine import converter_para_pdf

FILTROS = [("Imagens", "*.png *.jpg *.jpeg *.bmp *.webp *.tif *.tiff *.gif"), ("Todos os arquivos", "*.*")]


class ConversorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Conversor PDF")
        self.geometry("740x520")
        self.minsize(600, 400)
        self.arquivos: list[str] = []
        self._montar_interface()

    def _montar_interface(self):
        corpo = ttk.Frame(self, padding=18)
        corpo.pack(fill="both", expand=True)

        ttk.Label(corpo, text="Conversor de imagens para PDF", font=("Sans", 17, "bold")).pack(anchor="w")
        ttk.Label(corpo, text="Selecione imagens, organize as páginas e gere um único PDF.").pack(anchor="w", pady=(4, 15))

        botoes = ttk.Frame(corpo)
        botoes.pack(fill="x", pady=(0, 8))
        ttk.Button(botoes, text="Adicionar imagens", command=self.adicionar).pack(side="left", padx=(0, 8))
        ttk.Button(botoes, text="Remover", command=self.remover).pack(side="left", padx=(0, 8))
        ttk.Button(botoes, text="Limpar", command=self.limpar).pack(side="left")

        lista_frame = ttk.Frame(corpo)
        lista_frame.pack(fill="both", expand=True)
        self.lista = tk.Listbox(lista_frame, selectmode=tk.EXTENDED, activestyle="none", exportselection=False)
        barra = ttk.Scrollbar(lista_frame, orient="vertical", command=self.lista.yview)
        self.lista.configure(yscrollcommand=barra.set)
        self.lista.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")

        organizacao = ttk.Frame(corpo)
        organizacao.pack(fill="x", pady=(8, 10))
        ttk.Button(organizacao, text="↑ Subir", command=lambda: self.mover(-1)).pack(side="left", padx=(0, 8))
        ttk.Button(organizacao, text="↓ Descer", command=lambda: self.mover(1)).pack(side="left")
        self.status = tk.StringVar(value="Nenhuma imagem selecionada")
        ttk.Label(organizacao, textvariable=self.status).pack(side="right")

        ttk.Button(corpo, text="Gerar PDF", command=self.gerar).pack(fill="x", ipady=9)

    def atualizar(self, selecao=None):
        self.lista.delete(0, tk.END)
        for caminho in self.arquivos:
            self.lista.insert(tk.END, Path(caminho).name)
        for indice in selecao or []:
            self.lista.selection_set(indice)
        quantidade = len(self.arquivos)
        self.status.set(f"{quantidade} imagem(ns) selecionada(s)" if quantidade else "Nenhuma imagem selecionada")

    def adicionar(self):
        selecionados = filedialog.askopenfilenames(parent=self, title="Escolha as imagens", filetypes=FILTROS)
        if selecionados:
            self.arquivos.extend(selecionados)
            self.atualizar()

    def remover(self):
        for indice in reversed(self.lista.curselection()):
            del self.arquivos[indice]
        self.atualizar()

    def limpar(self):
        self.arquivos.clear()
        self.atualizar()

    def mover(self, direcao):
        indices = self.lista.curselection()
        if len(indices) != 1:
            messagebox.showinfo("Organizar", "Selecione apenas uma imagem para mover.", parent=self)
            return
        atual = indices[0]
        novo = atual + direcao
        if 0 <= novo < len(self.arquivos):
            self.arquivos[atual], self.arquivos[novo] = self.arquivos[novo], self.arquivos[atual]
            self.atualizar([novo])
            self.lista.see(novo)

    def gerar(self):
        if not self.arquivos:
            messagebox.showwarning("Aviso", "Adicione pelo menos uma imagem.", parent=self)
            return
        destino = filedialog.asksaveasfilename(
            parent=self, title="Salvar PDF", defaultextension=".pdf",
            filetypes=[("PDF", "*.pdf")], initialfile="imagens.pdf"
        )
        if not destino:
            return
        try:
            self.config(cursor="watch")
            self.update_idletasks()
            converter_para_pdf(self.arquivos, destino)
        except Exception as erro:
            messagebox.showerror("Erro na conversão", f"Não foi possível gerar o PDF:\n{erro}", parent=self)
        else:
            messagebox.showinfo("PDF criado", f"Arquivo salvo em:\n{destino}", parent=self)
        finally:
            self.config(cursor="")


if __name__ == "__main__":
    ConversorApp().mainloop()
