import config
from parcelamento_contrato import parcelamento_contrato

def estudio_orcamento():
    print("\nVoce escolheu estudio\n")

    estacionamento = input("Gostaria de uma vaga de estacionamento? (S/N)\n").upper() 

    while estacionamento != "S" and estacionamento != "N":
        print("\nOpção inválida, tente novamente.\n")
        estacionamento = input("Gostaria de uma vaga de estacionamento? (S/N)\n").upper()

    if estacionamento == "S":
        config.valor_final += 250

    adicional_vaga = input("""Por padrao, o estacionamento do estudio contem 2 vagas!
          
Gostaria de adicionar mais vagas? (S/N)""")
    
    while adicional_vaga != "S" and adicional_vaga != "N":
        print("\nOpção inválida, tente novamente.\n")
        adicional_vaga = input("""Por padrao, o estacionamento do estudio contem 2 vagas!
Gostaria de adicionar mais vagas? (S/N)""")
        
    if adicional_vaga == "S":
        print("\nQuantas vagas gostaria de adicionar?")
        vagas = int(input())
        while vagas < 1:
            print("\nOpção inválida, tente novamente.\n")
            print("\nQuantas vagas gostaria de adicionar?")
            vagas = int(input())
        config.valor_final += vagas * 60

    parcelamento_contrato()

    return