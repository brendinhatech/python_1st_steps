#o primeiro Hello World a gente nao esquece
print ("Hello, World!")

#Brainstorm w/ Python

#declaracao de variaveis
a = 5
b = 3

#primeiras operacoes
soma = a+b

print (soma)

idade = soma

#estruturas de repeticao
if idade >= 10:
    print ("Você tem mais de 10 anos")
else:
    print ("Você tem menos de 10 anos.")


p1 = 2
p2 = 0
p3 = 0

ptotal = (p1+p2+p3)/3

if ptotal == 10:
    print ('The best!!!')
elif ptotal >=7:
    print ('Ok neh...')
elif ptotal >= 5:
    print ('Ta valendo...')
else:
    print ("Jacqin falou que nao ta bom.... melhore...")

#descobrindo que eu nao preciso declarar a variavel
    frutas = ['pera','uva','maçã']
    for fruta in frutas:
        print (fruta)

cont = 0

while cont < 5:
    print (cont)
    cont+=1