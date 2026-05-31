import config
from resumo_final import resumo_final

def parcelamento_contrato():
    config.valor_contrato

    print(f"\nValor do contrato: R${config.valor_contrato}\n")

    print("Gostaria de parcelar o contrato? (S/N)")
    parcelamento = input().upper()
    while parcelamento != "S" and parcelamento != "N":
        print("\nOpção inválida, tente novamente.\n")
        print("Gostaria de parcelar o contrato? (S/N)")
        parcelamento = input().upper()
    
    if parcelamento == "S":
        print("\nEm quantas vezes gostaria de parcelar? (ate 5 vezes)")
        parcelas = int(input())
        while parcelas > 5 or parcelas < 1:
            print("\nOpção inválida, tente novamente.\n")
            print("Em quantas vezes gostaria de parcelar? (ate 5 vezes)")
            parcelas = int(input())
        config.numeros_parcelas = parcelas

    resumo_final()

        