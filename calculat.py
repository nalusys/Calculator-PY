import tkinter as tk

# criar janela primeiro
janela = tk.Tk()
janela.title("Calculator2506")
janela.geometry("300x400")
janela.configure(background="#0f172a")

# Visor
entrada = tk.Entry(janela, font=("arial", 20), bd=5, justify="right")
entrada.pack(fill="both", ipadx=8, ipady=15, pady=10)

#funcoes
def clicar(valor):
    entrada.insert(tk.END,str(valor))
def limpar():
        global primeiro_numero, operador
        entrada.delete(0,tk.END)
        primeiro_numero=None
        operador=None
        
def definir_operador(op):
    global primeiro_numero, operador
    try:
        primeiro_numero = float(entrada.get())
        operador = op
        entrada.delete(0, tk.END)
    except:
        entrada.delete(0, tk.END)
        entrada.insert(0, "Error")


def calcular():
    global primeiro_numero, operador
    try:
        segundo_numero = float(entrada.get())
        if operador == "+":
            resultado = primeiro_numero + segundo_numero
        elif operador == "-":
            resultado = primeiro_numero - segundo_numero
        elif operador == "*":
            resultado = primeiro_numero * segundo_numero
        elif operador == "/":
            resultado = primeiro_numero / segundo_numero
        else:
            resultado = ""
        entrada.delete(0, tk.END)
        entrada.insert(0, str(resultado))
    except:
        entrada.delete(0, tk.END)
        entrada.insert(0, "Error")


# Frame
frame = tk.Frame(janela, bg="#0f172a")
frame.pack()

def criar_botao(texto, linha, coluna, comando):
    tk.Button(
        frame,
        text=texto,
        width=5,
        height=2,
        font=("arial", 14),
        command=comando
    ).grid(row=linha, column=coluna, padx=5, pady=5)


# criar botoes
criar_botao('7', 1, 0, lambda: clicar(7))
criar_botao('8', 1, 1, lambda: clicar(8))
criar_botao('9', 1, 2, lambda: clicar(9))
criar_botao('/', 1, 3, lambda: definir_operador('/'))

criar_botao('4', 2, 0, lambda: clicar(4))
criar_botao('5', 2, 1, lambda: clicar(5))
criar_botao('6', 2, 2, lambda: clicar(6))
criar_botao('*', 2, 3, lambda: definir_operador('*'))

criar_botao('1', 3, 0, lambda: clicar(1))
criar_botao('2', 3, 1, lambda: clicar(2))
criar_botao('3', 3, 2, lambda: clicar(3))
criar_botao('-', 3, 3, lambda: definir_operador('-'))

criar_botao('0', 4, 0, lambda: clicar(0))
criar_botao('.', 4, 1, lambda: clicar('.'))
criar_botao('=', 4, 2, calcular)
criar_botao('+', 4, 3, lambda: definir_operador('+'))

# botao limpar
tk.Button(
    janela,
    text="c",
    bg="#2657dc",
    fg="white",
   command= limpar 
).pack(fill="both", padx=10, pady=5)

janela.mainloop()
