comando = 'start'
 
if comando == 'start':
    print('iniciar')
elif comando == 'stop':
    print('parar')
else:
    print('Erro')
##########################################################
 
match comando:
    case "start":
        print("Iniciar")
    case "stop":
        print("parar")
    case _:
        print("Erro")
########################################################
 
opcao = input('Insira 1 ou 2')
 
match opcao:
    case '1':
        print('cadastrar')
    case '2':
        print('Listar!')
    case _:
        print('valor inválido')
####################################################

dados = ['produto', 'arroz', 10]

match dados:
    case ('produto', nome, qtd):
        print(f'{nome} - {qtd}')
    case _:
        print('formato invalido')
#####################################################

lista = [1, 2, 3]

match lista:
    case [1, 2, 3]:
        print('lista completa')
    case _:
        print('lista incompleta')
#######################################################

if tipo == 'A' and status = 'ativo':
    print('faca alguma coisa')
elif tipo == 'B' and status = 'inativo':
    print('faca outra coisa')
    
match (tipo, status):
    case ('A', 'ativo'):
        print('faca alguma coisa')
    case ('B', 'inativo'):
        print('faca outra coisa')
#########################################################

n = int(input('insira um numero: '))

match numero:
    case _ if numero %2 ==0:
        print('par')
    case _:
        print('impar')
#########################################################

# Ex.1

dia = int(input("Digite um número de 1 a 7: "))

match dia:
    case 1:
        print("Domingo")
    case 2:
        print("Segunda")
    case 3:
        print("Terca")
    case 4:
        print("Quarta")
    case 5:
        print("Quinta")
    case 6:
        print("Sexta")
    case 7:
        print("Sabado")
    case _:
        print("Numero invalido")
        
# Ex.2

universidade = input("Digite a universidade: ")

match universidade:
    case "fiap":
        print("Bem vindo a engenharia de software")
    
    case "usp":
        print("Voce ta ferrado! Vai precisar estudar muito!")
    
    case "MIT":
        print("Voce e um monstro!")
    
    case _:
        print("Erro!")
        
# Ex.3

nota = float(input("Digite a nota: "))

match True:
    case _ if nota >= 7:
        print("Aprovado")
    
    case _ if nota >= 5:
        print("Recuperacao")
    
    case _:
        print("Reprovado")

# Ex.4

comando = ['ola', '']

while comando != "sair":
    comando = input("Digite algo: ")

    match comando:
        case "sair":
            print("Encerrando")
        case _:
            print("Comando inválido")