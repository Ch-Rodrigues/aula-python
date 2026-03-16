dias = int(input("Insira a quantidade de dias letivos: "))
cdias = float(dias*0.25)
faltasp = int(dias-cdias)
if(rdias <= cdias):
    print("Você foi aprovado!")
else:
    print("Você reprovou.")
