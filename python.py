import tkinter as tk

# Cria a janela principal
janela = tk.Tk()
janela.title("Exemplo Caixa de Texto")


# Cria a caixa de texto
caixa_texto = tk.Entry(janela, width=30)
caixa_texto.pack()  # Posiciona a caixa de texto na janela

# Cria um botão (opcional) para obter o conteúdo da caixa de texto
def obter_texto():
    texto = caixa_texto.get()
    print(f"Texto digitado: {texto}")

botao = tk.Button(janela, text="Obter Texto", command=obter_texto)
botao.pack()

# Executa a janela
janela.mainloop()