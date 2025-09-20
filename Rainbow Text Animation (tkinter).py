import tkinter as tk
import random

def exibir_texto_colorido():
    """Obtém o texto da entrada e o exibe com letras coloridas."""
    texto_digitado = entrada_texto.get("1.0", tk.END).strip()
    if not texto_digitado:
        return

    # Habilita a área de exibição para permitir alterações
    area_exibicao.config(state="normal")
    
    # Limpa a área de exibição
    area_exibicao.delete("1.0", tk.END)

    # Cores predefinidas para as letras
    cores = ["red", "green", "blue", "purple", "orange", "cyan", "magenta", "lime green", "gold"]

    # Itera sobre cada caractere do texto e o insere com uma cor aleatória
    for char in texto_digitado:
        cor_aleatoria = random.choice(cores)
        area_exibicao.insert(tk.END, char, cor_aleatoria)
        
    # Desabilita a área de exibição novamente para evitar edição manual
    area_exibicao.config(state="disabled")

def criar_gui():
    """Cria e configura a interface gráfica com Tkinter."""
    global entrada_texto, area_exibicao

    # Configuração da janela principal
    janela = tk.Tk()
    janela.title("Exibindo Texto Colorido")
    janela.geometry("600x400")
    janela.resizable(False, False)

    # Frame para agrupar os widgets
    frame_principal = tk.Frame(janela, padx=10, pady=10)
    frame_principal.pack(expand=True, fill=tk.BOTH)

    # Área de entrada de texto
    label_entrada = tk.Label(frame_principal, text="Digite seu texto aqui:", font=("Helvetica", 12))
    label_entrada.pack(pady=(0, 5), anchor="w")

    entrada_texto = tk.Text(frame_principal, height=5, font=("Helvetica", 12), wrap="word", relief="groove", borderwidth=2)
    entrada_texto.pack(fill=tk.X, pady=(0, 10))

    # Botão para exibir o texto
    botao_exibir = tk.Button(frame_principal, text="Exibir Texto Colorido", font=("Helvetica", 12, "bold"), command=exibir_texto_colorido, bg="#4CAF50", fg="white", activebackground="#45a049")
    botao_exibir.pack(pady=(0, 10), fill=tk.X)

    # Área de exibição do texto colorido
    label_exibicao = tk.Label(frame_principal, text="Resultado:", font=("Helvetica", 12))
    label_exibicao.pack(pady=(0, 5), anchor="w")

    area_exibicao = tk.Text(frame_principal, font=("Helvetica", 14), wrap="word", relief="groove", borderwidth=2, state="disabled", bg="#f0f0f0")
    area_exibicao.pack(expand=True, fill=tk.BOTH)

    # Define as tags para as cores no widget Text
    for cor in ["red", "green", "blue", "purple", "orange", "cyan", "magenta", "lime green", "gold"]:
        area_exibicao.tag_configure(cor, foreground=cor)

    janela.mainloop()

if __name__ == "__main__":
    criar_gui()