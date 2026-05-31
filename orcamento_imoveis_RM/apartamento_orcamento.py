from parcelamento_contrato import parcelamento_contrato
import config

def apartamento_orcamento():
    global valor_final, valor_contrato
    print("\nVoce escolheu apartamento\n")

    quartos = int(input("Deseja 1 ou 2 quartos?: "))

    while quartos != 1 and quartos != 2:
        print("\nOpção inválida, tente novamente.\n")
        quartos = int(input("Deseja 1 ou 2 quartos?: "))

    if quartos == 2:
        config.valor_final += 200

    print("Gostaria de uma vaga de garagem? (S/N)")

    garagem = input().upper()

    while garagem != "S" and garagem != "N":
        print("\nOpção inválida, tente novamente.\n")
        print("Gostaria de uma vaga de garagem? (S/N)")
        garagem = input().upper()

    if garagem == "S":
        config.valor_final += 300

    print("Possui criancas? (S/N)")
    criancas = input().upper()

    while criancas != "S" and criancas != "N":
        print("\nOpção inválida, tente novamente.\n")
        print("Possui criancas? (S/N)")
        criancas = input().upper()

    if criancas == "N":
        config.valor_final = config.valor_final - config.valor_final * 0.05

    parcelamento_contrato()

    return