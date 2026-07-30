#OBJETIVO: Criar um programa que descubra qual é o maior número entre os dois números digitados pelo usuário.
#Receber os dois números digitados pelo usuário
#Validar se os números digitados são inteiros 
#Validar se os números digitados forem iguais
#Validar se os números digitados são válidos
#Imprimir o maior número entre os dois digitados
#Imprimir uma mensagem caso os números sejam iguais 
#Imprimir uma mensagem de erro caso os números digitados não seja válidos

# entrada -> processamento -> saída

#metodo / função que verifica qual é o maior número entre os dois números digitados
def maior_numero(num1, num2):
    numero_maior = max(num1, num2)
    return numero_maior

#recebe os dois números digitados e valida se são inteiros
try: #tratamento de erros

    #variáveis
    num1 = int(input("Digite o primeiro número: "))
    num2 = int(input("Digite o segundo número: "))

    #Processamento: dos valores dentro da variável "resultado"
    resultado = maior_numero(num1, num2)

    #Saída:
    if num1 == num2: #Condição "se" o num1 é igual ao num2
        print(f"os números são iguais.")
    elif num1 > num2: #Condição "se não, se" o num1 é maior que num2
        print(f"o {num1} é maior que {num2}")  
    else: #Condição "se não" o num2 é maior
        print(f"O {num2} é maior.")

    #Caso, dê algum erro, imprime a mensagem abaixo.
except:
    print("Por favor, digite apenas números inteiros.")
