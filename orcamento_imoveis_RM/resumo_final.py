
from gerar_csv import gerar_csv
import parcelamento_contrato
import config


def resumo_final():

    conta_parcelas = 0

    if config.numeros_parcelas > 0:
        conta_parcelas = config.valor_contrato / config.numeros_parcelas
        config.valor_parcelas = conta_parcelas
    else:
        conta_parcelas = config.valor_contrato

    print(f"""Resumo do orçamento:
          
    Tipo de imóvel: {config.tipo_imovel}      
    Valor do contrato: R${config.valor_contrato}
    Numero de parcelas: {config.numeros_parcelas}    
    Valor das parcelas do contrato: R$ {conta_parcelas:.2f}
    Aluguel final do imóvel: R${config.valor_final}
    """)

    resposta = input("Deseja gerar um arquivo CSV com o resumo do orçamento? (S/N): ").upper()

    while resposta != "S" and resposta != "N":
        print("\nOpção inválida, tente novamente.\n")
        resposta = input("Deseja gerar um arquivo CSV com o resumo do orçamento? (S/N): ").upper()

    if resposta == "S":
        gerar_csv()

    else:
        print("Voltando ao menu principal...")
    
    return


