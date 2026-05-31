import csv
import config

def gerar_csv():

    meses = ["Janeiro", 
             "Fevereiro", 
             "Março", 
             "Abril", 
             "Maio", 
             "Junho", 
             "Julho", 
             "Agosto", 
             "Setembro", 
             "Outubro", 
             "Novembro", 
             "Dezembro"
    ]

    with open(
        "orcamento.csv",
        mode="w",
        newline="",
        encoding="utf-8"
    ) as arquivo: 
    
        escritor = csv.writer(arquivo, delimiter=";")

        escritor.writerow(["Tipo de Imóvel", config.tipo_imovel])

        escritor.writerow(["Mes", "Valor Aluguel"])

        for indice, mes in enumerate(meses):

            if indice < config.numeros_parcelas:
                valor_mes = (
                    config.valor_final + config.valor_parcelas
                )
            else:
                valor_mes = config.valor_final
 
            escritor.writerow([
                mes,
                valor_mes
            ])

    print("\nCSV gerado com sucesso!")

