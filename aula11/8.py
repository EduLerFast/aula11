def converter_metros_para_centimetros():
    metros = float (input('metros:'))
    centimetros = metros * 100
    print(f'{metros} m = {centimetros} cm')

def calcular_area_circulo():
    raio = float (input('informe o raio de um circulo:'))
    area= float ((raio ** 2) * 3.14)
    print(f'com um circulo de raio {raio} temos um circulo:')

def calcular_area_quadrado():
    lado = float(input('Informe  de um quadrado: '))        
    dobro = (lado**2) * 2                   
    area = lado**2  
    print(f'O dobro área do quadrado informado é de {dobro}')


def menu():
    while True:
        print('\n--menu de opçoes')
        print('1- converter metros para centimetros')
        print('2- calcular area do circulo')
        print('3- calcular area do quadrado')
        print('0- sair')
        
        opcao= input('escolha uma opçao:')
        if opcao == '1':
            converter_metros_para_centimetros()
        elif opcao== '2':
            calcular_area_circulo()
        elif opcao== '3':
            calcular_area_quadrado()
        elif opcao=='0':
            print('saindo do programa.')
            break
        else:
            print('opção invalida')

#iniciar menu
menu()

