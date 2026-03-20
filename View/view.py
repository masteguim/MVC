import tkinter as tk
from tkinter import ttk
from tkinter import *
from tkinter import messagebox

from Model.Model import ContaCorrente


class Interfaceconta:
    def __init__(self, root):
        self.root = root
        self.root.geometry('1800x900')
        self.root.title("CONTA BANCÁRIA")
        self.root.resizable(False, False)

class ContaCorrente(Interfaceconta):

    def __init__(self, root):
        super().__init__(root)
        # Nome
        tk.Label(self.root, text="Nome").grid(row=0, column=0)
        self.ent_nome = tk.Entry(root)
        self.ent_nome.pack(pady=5)

        # CPF
        tk.Label(self.root, tet = "CPF").grid(row=1, column=0)
        self.ent_cpf = tk.Entry(root)
        self.ent_cpf.pack(pady=5)

        # Saldo Inicial
        tk.Label(self.root, text="Saldo Inicial R$:").grid(row=2, column=0)
        self.ent_saldo_inicial = tk.Entry(root)
        self.ent_saldo_inicial.pack(pady=5)

        #Botão
        self.btn_imprimir = tk.Button(root, text="Imprimir Dados", command=self.imprimir_dados)
        self.btn_imprimir.pack(pady=20)

    def imprimir_dados(self):
        nome = self.ent_nome.get()
        cpf = self.ent_cpf.get()
        saldo_inicial = self.ent_saldo_inicial.get()

        try:
            saldo_inicial = float(saldo_inicial.raplace(',' , '.'))

            relatorio= (
                    f"Nome: {nome}\n"
                    f"CPF: {cpf}\n"
                    f"Saldo Inicial: {saldo_inicial:,.2f}\n"
            )

            print(relatorio)
            messagebox.showinfo("Resumo Conta", relatorio)

        except ValueError:
            messagebox.showerror("Erro", "Erro de dados")

if __name__ == '__main__':
    root = tk.Tk()
    conta = ContaCorrente(root)
    root.mainloop()


