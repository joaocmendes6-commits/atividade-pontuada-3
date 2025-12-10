import os
import time

os.system("cls || clear")

aviões = [None] * 4
assentos = [0] * 4
reservas = []


class Reserva:
    def __init__(self, numero_aviao, nome_passageiro):
        self.numero_aviao = numero_aviao
        self.nome_passageiro = nome_passageiro

    def __str__(self):
        return f"Avião: {self.numero_aviao} | Passageiro: {self.nome_passageiro}"


def registrar_aviões():
    for i in range(4):
        aviões[i] = input(f"Digite o número do avião {i + 1}: ")


def registrar_assentos():
    for i in range(4):
        assentos[i] = int(input(f"Digite a quantidade de assentos disponíveis para o avião {aviões[i]}: "))


def realizar_reserva():
    if len(reservas) >= 20:
        print("\nLimite de reservas alcançado!")
        return

    numero_aviao = input("Digite o número do avião para a reserva: ")

    if numero_aviao not in aviões:
        print("Este avião não existe!")
        return

    indice_aviao = aviões.index(numero_aviao)
    if assentos[indice_aviao] == 0:
        print("Não há assentos disponíveis para este avião!")
        return

    nome_passageiro = input("Digite o nome do passageiro: ")

    nova_reserva = Reserva(numero_aviao, nome_passageiro)
    reservas.append(nova_reserva)

    assentos[indice_aviao] -= 1

    print("\nReserva realizada com sucesso!")

def consultar_por_aviao():
    numero_aviao = input("Digite o número do avião para consulta: ")

    if numero_aviao not in aviões:
        print("Este avião não existe!")
        return

    reservas_aviao = [reserva for reserva in reservas if reserva.numero_aviao == numero_aviao]

    if not reservas_aviao:
        print("Não há reservas realizadas para este avião!")
        return

    print("\nReservas para o avião:", numero_aviao)
    for reserva in reservas_aviao:
        print(reserva)

def consultar_por_passageiro():
    nome_passageiro = input("Digite o nome do passageiro para consulta: ")

    reservas_passageiro = [reserva for reserva in reservas if reserva.nome_passageiro.lower() == nome_passageiro.lower()]

    if not reservas_passageiro:
        print("Não há reservas realizadas para este passageiro!")
        return

    print(f"\nReservas para o passageiro {nome_passageiro}:")
    for reserva in reservas_passageiro:
        print(reserva)

def mostrar_menu():
    print("""
    --- Sistema de Reservas Sweet Flight ---
    1 - Registrar aviões
    2 - Registrar assentos
    3 - Realizar reserva
    4 - Consultar reservas por avião
    5 - Consultar reservas por passageiro
    6 - Encerrar
    """)

def main():
    while True:
        mostrar_menu()

        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("\nOpção inválida! Digite um número...")
            time.sleep(2)
            os.system("cls || clear")
            continue

        if opcao == 1:
            registrar_aviões()
        elif opcao == 2:
            registrar_assentos()
        elif opcao == 3:
            realizar_reserva()
        elif opcao == 4:
            consultar_por_aviao()
        elif opcao == 5:
            consultar_por_passageiro()
        elif opcao == 6:
            print("\nSistema encerrado.")
            break
        else:
            print("\nOpção inválida. Tente novamente.")

        time.sleep(2)
        os.system("cls || clear")

main()
