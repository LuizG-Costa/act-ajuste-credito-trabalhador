import json
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os

CORES = {
    "fundo": "#2e2e2e",
    "fundo_texto": "#1e1e1e",
    "texto": "#dcdcdc",
    "primaria": "#007acc",
    "primaria_hover": "#009afe",
    "selecao": "#3a3d41"
}

FONTE_PADRAO = ("Segoe UI", 10)
FONTE_TITULO = ("Segoe UI", 11, "bold")

TITULO_APP = "Normalizador JSON — Crédito ao Trabalhador"

def zfill_if_short(value, size):
    s = str(value)
    return s.zfill(size)

def _aplicar_regras_em_objeto(obj):
    if not isinstance(obj, dict): return obj
    if "contrato" in obj: obj["contrato"] = zfill_if_short(obj["contrato"], 15)
    if "ifConcessora.codigo" in obj: obj["ifConcessora.codigo"] = zfill_if_short(obj["ifConcessora.codigo"], 3)
    return obj

def aplicar_regras(dados):
    novo = json.loads(json.dumps(dados))
    if isinstance(novo, list): return [_aplicar_regras_em_objeto(item) for item in novo]
    else: return _aplicar_regras_em_objeto(novo)

def calcular_correcoes(texto_atual):
    dados = json.loads(texto_atual)
    corrigido = aplicar_regras(dados)
    registros = []
    
    lista_original = dados if isinstance(dados, list) else [dados]
    lista_corrigida = corrigido if isinstance(corrigido, list) else [corrigido]

    for i, (item_original, item_corrigido) in enumerate(zip(lista_original, lista_corrigida)):
        if not isinstance(item_original, dict): continue

        item_numero = i + 1

        if "contrato" in item_original:
            antes = str(item_original.get("contrato", ""))
            depois = str(item_corrigido.get("contrato", ""))
            if antes != depois:
                registros.append({"item": item_numero, "campo": "Contrato", "antes": antes, "depois": depois})
        
        if "ifConcessora.codigo" in item_original:
            antes = str(item_original.get("ifConcessora.codigo", ""))
            depois = str(item_corrigido.get("ifConcessora.codigo", ""))
            if antes != depois:
                registros.append({"item": item_numero, "campo": "ifConcessora.codigo", "antes": antes, "depois": depois})
                
    return registros, dados, corrigido

janela = tk.Tk()
janela.title(TITULO_APP)
janela.geometry("950x700")
janela.configure(bg=CORES["fundo"])

lbl_header = tk.Label(
    janela,
    text="Normalizador JSON — Crédito ao Trabalhador",
    bg=CORES["fundo"],
    fg=CORES["texto"],
    font=("Segoe UI", 14, "bold")
)
lbl_header.pack(pady=(16, 4), padx=10)

style = ttk.Style(janela)
style.theme_use('clam')
style.configure('TButton', background=CORES["primaria"], foreground=CORES["texto"], font=FONTE_PADRAO, borderwidth=0, padding=8)
style.map('TButton', background=[('active', CORES["primaria_hover"])])
style.configure('TFrame', background=CORES["fundo"])
style.configure('TLabel', background=CORES["fundo"], foreground=CORES["texto"], font=FONTE_PADRAO)
style.configure('Treeview', background=CORES["fundo_texto"], foreground=CORES["texto"], fieldbackground=CORES["fundo_texto"], font=FONTE_PADRAO)
style.configure('Treeview.Heading', background=CORES["fundo"], foreground=CORES["texto"], font=FONTE_TITULO)
style.map('Treeview', background=[('selected', CORES["primaria"])])

frame_botoes = ttk.Frame(janela, style='TFrame')
frame_botoes.pack(pady=15, padx=10)

caminho_arquivo = None

def abrir_arquivo():
    global caminho_arquivo
    caminho = filedialog.askopenfilename(title="Selecione um arquivo JSON", filetypes=[("Arquivos JSON", "*.json")])
    if not caminho: return
    try:
        with open(caminho, "r", encoding="utf-8") as f: dados = json.load(f)
        texto.delete("1.0", tk.END); texto.insert(tk.END, json.dumps(dados, indent=4, ensure_ascii=False))
        caminho_arquivo = caminho; janela.title(f"{TITULO_APP} - {caminho}")
    except Exception as e: messagebox.showerror("Erro", f"Não foi possível abrir o arquivo:\n{e}")

def salvar_arquivo():
    conteudo = texto.get("1.0", tk.END).strip()
    if not conteudo: return messagebox.showwarning("Atenção", "Não há conteúdo para salvar.")
    try: dados = json.loads(conteudo)
    except Exception as e: return messagebox.showerror("Erro", f"JSON inválido. Corrija antes de salvar.\n\n{e}")
    
    nome_base = os.path.basename(caminho_arquivo) if caminho_arquivo else "arquivo_corrigido.json"
    caminho_sugerido = "Correção_" + nome_base

    caminho = filedialog.asksaveasfilename(title="Salvar arquivo JSON", defaultextension=".json", filetypes=[("Arquivos JSON", "*.json")], initialfile=caminho_sugerido)
    
    if caminho:
        try:
            with open(caminho, "w", encoding="utf-8") as f: json.dump(dados, f, indent=4, ensure_ascii=False)
            messagebox.showinfo("Sucesso", "Arquivo salvo com sucesso!"); janela.title(f"{TITULO_APP} - {caminho}")
        except Exception as e: messagebox.showerror("Erro", f"Não foi possível salvar o arquivo:\n{e}")

def abrir_popup_correcoes():
    conteudo = texto.get("1.0", tk.END).strip()
    if not conteudo: return messagebox.showwarning("Atenção", "Abra um arquivo JSON antes.")
    try:
        registros, dados_original, dados_corrigidos = calcular_correcoes(conteudo)
    except Exception as e: return messagebox.showerror("Erro", f"Não foi possível analisar o JSON:\n\n{e}")

    popup = tk.Toplevel(janela)
    popup.title("Campos a Corrigir")
    popup.geometry("800x420")
    popup.configure(bg=CORES["fundo"])
    popup.transient(janela); popup.grab_set()

    lbl_texto = "Abaixo estão os campos que serão ajustados:" if registros else "Nenhuma alteração necessária encontrada. Os campos já atendem às regras."
    lbl = ttk.Label(popup, text=lbl_texto, justify="left", anchor="w", style='TLabel')
    lbl.pack(padx=12, pady=(12, 6), anchor="w")

    frame_tabela = ttk.Frame(popup)
    frame_tabela.pack(fill="both", expand=True, padx=12, pady=6)
    
    colunas = ("item", "campo", "antes", "depois")
    tree = ttk.Treeview(frame_tabela, columns=colunas, show="headings", height=10)
    
    tree.heading("item", text="Item Nº")
    tree.column("item", width=80, anchor="center")
    
    tree.heading("campo", text="Campo")
    tree.column("campo", width=200, anchor="w")
    
    tree.heading("antes", text="Valor Anterior")
    tree.column("antes", width=220, anchor="w")
    
    tree.heading("depois", text="Valor Corrigido")
    tree.column("depois", width=220, anchor="w")

    tree.pack(side="left", fill="both", expand=True)

    scrollbar = ttk.Scrollbar(frame_tabela, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side="right", fill="y")

    for r in registros:
        tree.insert("", tk.END, values=(r["item"], r["campo"], r["antes"], r["depois"]))

    frame_acoes = ttk.Frame(popup)
    frame_acoes.pack(pady=15)

    def acao_corrigir():
        novo_conteudo_str = json.dumps(dados_corrigidos, indent=4, ensure_ascii=False)
        texto.delete("1.0", tk.END); texto.insert(tk.END, novo_conteudo_str)
        messagebox.showinfo("Correção aplicada", "As correções foram aplicadas à prévia.\nClique em 'Salvar Alterações' para gravar o arquivo.")
        if not janela.title().endswith("*"): janela.title(janela.title() + " *")
        popup.destroy()

    btn_corrigir = ttk.Button(frame_acoes, text="Corrigir", command=acao_corrigir, style='TButton')
    btn_corrigir.pack(side=tk.LEFT, padx=6)
    if not registros: btn_corrigir.config(state="disabled")

    btn_cancelar = ttk.Button(frame_acoes, text="Cancelar", command=popup.destroy, style='TButton')
    btn_cancelar.pack(side=tk.LEFT, padx=6)

btn_abrir = ttk.Button(frame_botoes, text="Abrir JSON", command=abrir_arquivo, style='TButton')
btn_abrir.pack(side=tk.LEFT, padx=8)
btn_correcoes = ttk.Button(frame_botoes, text="Corrigir campos", command=abrir_popup_correcoes, style='TButton')
btn_correcoes.pack(side=tk.LEFT, padx=8)
btn_salvar = ttk.Button(frame_botoes, text="Salvar Alterações", command=salvar_arquivo, style='TButton')
btn_salvar.pack(side=tk.LEFT, padx=8)

texto = tk.Text(janela, undo=True, wrap="none", bg=CORES["fundo_texto"], fg=CORES["texto"], font=("Consolas", 11), selectbackground=CORES["primaria"], insertbackground=CORES["texto"], borderwidth=0, highlightthickness=1, highlightbackground=CORES["selecao"])
texto.pack(padx=10, pady=(0, 10), fill="both", expand=True)

if __name__ == "__main__":
    janela.mainloop()