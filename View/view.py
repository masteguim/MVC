import tkinter as tk
from tkinter import messagebox


class Interfaceconta:
    def __init__(self, root):
        self.root = root
        self.root.geometry('500x250')
        self.root.title("CONTA BANCÁRIA")
        self.root.resizable(False, False)


class ContaView(Interfaceconta):

    def __init__(self, root):
        super().__init__(root)

        # Nome
        tk.Label(self.root, text="Nome").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.ent_nome = tk.Entry(self.root, width=30)
        self.ent_nome.grid(row=0, column=1, padx=10, pady=10)

        # CPF
        tk.Label(self.root, text="CPF").grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.ent_cpf = tk.Entry(self.root, width=30)
        self.ent_cpf.grid(row=1, column=1, padx=10, pady=10)

        # Saldo Inicial
        tk.Label(self.root, text="Saldo Inicial R$:").grid(row=2, column=0, padx=10, pady=10, sticky="w")
        self.ent_saldo_inicial = tk.Entry(self.root, width=30)
        self.ent_saldo_inicial.grid(row=2, column=1, padx=10, pady=10)

        # Botão
        self.btn_imprimir = tk.Button(self.root, text="Imprimir Dados", command=self.imprimir_dados)
        self.btn_imprimir.grid(row=3, column=0, columnspan=2, pady=20)

    def imprimir_dados(self):
        nome = self.ent_nome.get()
        cpf = self.ent_cpf.get()
        saldo_inicial = self.ent_saldo_inicial.get()

        try:
            saldo_inicial = float(saldo_inicial.replace(',', '.'))

            relatorio = (
                f"Nome: {nome}\n"
                f"CPF: {cpf}\n"
                f"Saldo Inicial: R$ {saldo_inicial:,.2f}\n"
            )

            print(relatorio)
            messagebox.showinfo("Resumo Conta", relatorio)

        except ValueError:
            messagebox.showerror("Erro", "Erro de dados")


if __name__ == '__main__':
    root = tk.Tk()
    conta = ContaView(root)
    root.mainloop()