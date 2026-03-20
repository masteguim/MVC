from datetime import *
from Model.Model import PessoaFisica, ContaCorrente

class ContaController:
    def __init__(self, view, banco_dados):
        self.view = view
        self.bancodedados = bancodedados
        self.proximo_numero = 1

    def criar_conta(self):
        dados =  self.view.obter_dados()
        nome = dados['nome'].strip()
        cpf = dados['cpf'].strip()
        saldo_texto = dados['saldo_texto'].strip()

        if not nome or not cpf or not saldo_texto:
            self.view.mostrar_erro("Erro.")
            return

        try:
            saldo_incial = float(saldo_texto)
        except ValueError:
            self.view.mostrar_erro("Erro.")
            return

        if saldo_incial < 0:
            self.view.mostrar_erro("Seu saldo é negativo.")
            return

        cliente = PessoaFisica(
            cpf = cpf,
            nome = nome,
            data_nascimento = date.today(),
            endereco= 'Não foi informado'
        )

        conta = ContaCorrente(
            cliente = cliente,
            numero = self.proximo_numero,
            agencia = self.bancodedados,
            limite = 500,
            limite_saques= 3
        )
        cliente.adicionar_conta(conta)
        conta.depositar(saldo_incial)

        self.banco_dados.adicionar_conta(conta)
        self.view.mostrar_conta()
        self.proximo_numero += 1