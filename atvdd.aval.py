'''DESAFIO 
Crie uma Calculadora de Elegibilidade para um benefício social, 
como o Auxílio Jovem Aprendiz 
O programa deve: 
*Coletar dados do usuário 
*Verificae os critérios exigidos
*Informar se a pessoa pode ou não receber benefício'''

'''nome = input("Digite seu nome: ")
idade = input("Digite sua idade: ")
cidade = input("Digite sua cidade: ")
renda = input("Digite sua renda: ")
status = input("Digite seu status (estudante, trabalhador, ou ambos): ")'''

idade = int(input("Digite sua idade: "))
if idade >= 14: 
    print("Tem mais de 14 anos")
if idade <= 24: 
    print("Tem até 24 anos")
if idade >= 14 and idade <=24: 
    print("Elegível")
if idade < 14:
    print("Não Elegível")
if idade > 24: 
    print("Não Elegível")



 
