from apartamento_orcamento import apartamento_orcamento
from casa_orcamento import casa_orcamento
from estudio_orcamento import estudio_orcamento
import config

def inicio():
    config.valor_final, config.valor_contrato

    print("\nBem vindo a o sistema!\n")

    loop = True

    while loop:
        escolha = input("""-------------------------  
     Menu Principal
-------------------------                        
Escolha o imovel desejado para verificar o orçamento: 
1) Apartamento
2) Casa
3) Estudio
4) Sair
""")

        match escolha:
            case "1":
                config.valor_final = 700
                config.tipo_imovel = "Apartamento"
                apartamento_orcamento()
            case "2":
                config.valor_final = 900
                config.tipo_imovel = "Casa"
                casa_orcamento()
            case "3":
                config.valor_final = 1200
                config.tipo_imovel = "Estudio"
                estudio_orcamento()
            case "4":
                print("Saindo do sistema...")
                loop = False
            case _:
                print("Opção inválida, tente novamente.")

inicio()