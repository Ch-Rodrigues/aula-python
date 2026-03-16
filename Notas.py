n1 = float(input("Insira sua primeira nota: "))
n2 = float(input("Insira a sua segunda nota: "))
n3 = float(input("Insira a sua terceira nota: "))
n4 = float(input("Insira a sua quarta nota: "))
media = float(n1+n2+n3+n4)/4
if(media >= 7):
    print("Você foi aprovado!")
else:
    print("Você reprovou.")