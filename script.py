vendas = float(input("Insira o total de vendas: "))

if(vendas >= 1000):
    desconto5 = float(vendas * 0.05)
    vdesconto5 = float(vendas - desconto5)
    print(f"O valor total a ser pago é de R${vendas:.2f}")
    print(f"O valor a ser pago é de R${desconto5:.2f}")
    print(f"O valor de desconto é de R${vdesconto5:.2f}")
else:
    desconto3 = float(vendas * 0.03)
    vdesconto3 = float(vendas - desconto3)
    print(f"O valor total a ser pago é de R${vendas:.2f}")
    print(f"O valor a ser pago é de R${desconto3:.2f}")
    print(f"O valor de desconto é de R${vdesconto3:.2f}")

