#!/usr/bin/env python3
import os
from pathlib import Path
from tkinter import *
from tkinter import filedialog, messagebox, ttk
from PIL import Image

# ==================== CONFIGURAÇÕES ====================
janela = Tk()
janela.title("Conversor Universal de Arquivos")
janela.geometry("620x520")
janela.resizable(True, True)

imagens = []

def selecionar_arquivos():
    global imagens
    arquivos = filedialog.askopenfilenames(
        title="Selecione as imagens",
        filetypes=[
            ("Imagens", "*.png *.jpg *.jpeg *.bmp *.webp *.tiff *.gif"),
            ("Todos os arquivos", "*.*")
        ]
    )
    if arquivos:
        imagens = list(arquivos)
        atualizar_lista()

def atualizar_lista():
    lista_imagens.delete(0, END)
    for img in imagens:
        lista_imagens.insert(END, os.path.basename(img))

def remover_selecionados():
    global imagens
    selecionados = lista_imagens.curselection()
    if not selecionados:
        return
    # Remover de trás pra frente para não bagunçar índices
    for index in sorted(selecionados, reverse=True):
        del imagens[index]
    atualizar_lista()

def limpar_lista():
    global imagens
    imagens.clear()
    atualizar_lista()

def gerar_pdf():
    if not imagens:
        messagebox.showwarning("Aviso", "Selecione pelo menos uma imagem!")
        return

    caminho_pdf = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF", "*.pdf")],
        title="Salvar PDF como..."
    )
    if not caminho_pdf:
        return

    try:
        lista_pil = []
        for arquivo in imagens:
            img = Image.open(arquivo)
            if img.mode != "RGB":
                img = img.convert("RGB")
            lista_pil.append(img)

        primeira = lista_pil[0]
        primeira.save(
            caminho_pdf,
            save_all=True,
            append_images=lista_pil[1:],
            quality=95,        # Qualidade boa
            optimize=True
        )
        messagebox.showinfo("Sucesso", f"PDF criado com sucesso!\n\n{caminho_pdf}")
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao gerar PDF:\n{str(e)}")

#  INTERFACE
Label(janela, text="Conversor de Imagens para PDF", font=("Arial", 16, "bold")).pack(pady=10)

frame_botoes = Frame(janela)
frame_botoes.pack(pady=8)

Button(frame_botoes, text="📁 Selecionar Imagens", font=("Arial", 11), 
       command=selecionar_arquivos, bg="#4CAF50", fg="white", width=20, height=2).grid(row=0, column=0, padx=5)

Button(frame_botoes, text="🗑 Remover Selecionados", font=("Arial", 11),
       command=remover_selecionados, bg="#f44336", fg="white", width=20, height=2).grid(row=0, column=1, padx=5)

Button(frame_botoes, text="🧹 Limpar Lista", font=("Arial", 11),
       command=limpar_lista, bg="#ff9800", fg="white", width=15, height=2).grid(row=0, column=2, padx=5)

# Lista com scrollbar
frame_lista = Frame(janela)
frame_lista.pack(pady=10, fill=BOTH, expand=True)

scrollbar = Scrollbar(frame_lista)
scrollbar.pack(side=RIGHT, fill=Y)

lista_imagens = Listbox(frame_lista, width=80, height=15, selectmode=MULTIPLE)
lista_imagens.pack(side=LEFT, fill=BOTH, expand=True)

scrollbar.config(command=lista_imagens.yview)
lista_imagens.config(yscrollcommand=scrollbar.set)

# Botão principal
Button(janela, text="📄 GERAR PDF", font=("Arial", 14, "bold"), 
       command=gerar_pdf, bg="#2196F3", fg="white", height=2).pack(pady=15, fill=X, padx=20)

janela.mainloop()
