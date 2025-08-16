from funcao5 import converter_metros_para_centimetros

from funcao6 import calcular_area_circulo

from funcao7 import calcular_area_quadrado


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

#iniciar o Menu
if __name__== "__main__":
    menu()
