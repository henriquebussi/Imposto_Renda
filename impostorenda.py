salario = round(float(input("Qual é o seu salario bruto: ")), 2)
escolha = input("Você deseja utilizar de algum desconto? \n 1 - Sim | Enter - Não \n")
if (escolha == "1"):
    escolha2 = input("Você quer descontar do seu 1 - INSS | Enter - padrão(607.2)? \n")
    if(escolha2 == "1"):
        inss = float(input("Qual é o seu INSS: "))
    else:
        inss = 607.2
else:
    inss=0

base_calculo = salario-inss


if (base_calculo <= 5000 ):
    print("Voce é insento de imposto de renda!")
    Aliquota = "0%"
    imposto = 0
elif (base_calculo > 5000):
    imposto = base_calculo*0.275-908.73
    if (base_calculo <= 7350):
        desconto = 978.62-(0.133145*salario)
        imposto = imposto-desconto
    imposto = round(imposto, 2)
    Aliquota = "27,5%"


print(f"Salario Bruto: R${salario} \n Aliquota Aplicada: {Aliquota} \n Valor Exato do Desconto: R${imposto} \n Salario Liquido: R${salario-imposto}")