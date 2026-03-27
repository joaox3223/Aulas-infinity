class contaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo
    def mostrar_saldo(self):
        return (f"Nome Titular: {self.titular} | saldo: {self.saldo}")

    def depositar(self, valor):
        self.saldo += valor
        print(f"{valor} Adicionado com sucesso")
        print(f"Seu saldo atual e de {self.mostrar_saldo()}")
    
    def sacar(self, valor):
        if self.saldo >= valor:
            self.saldo -= valor
            print(f"Saque efetuado com sucesso")

            print(f"Seu saldo atual e de {self.mostrar_saldo()}")
        else:
            print("Erro saldo insuficiente")    
    
minha_conta = contaBancaria("Danilo", 1500)
minha_conta.mostrar_saldo()
minha_conta.depositar(3000)
minha_conta.sacar(1500)