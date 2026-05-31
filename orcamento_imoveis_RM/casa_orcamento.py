import config
from parcelamento_contrato import parcelamento_contrato

def casa_orcamento():
    print("\nVoce escolheu casa\n")

    print("Gostaria de 1 ou 2 quartos?")

    quartos = int(input())
    while quartos != 1 and quartos != 2:
        print("\nOpção inválida, tente novamente.\n")
        print("Gostaria de 1 ou 2 quartos?")
        quartos = int(input())

    if quartos == 2:
        config.valor_final += 250              

    parcelamento_contrato()

    return