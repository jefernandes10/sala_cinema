def criar_sala(qtd_fileiras, qtd_assentos):

    return [["[ ]" for _ in range(qtd_assentos)] for _ in range(qtd_fileiras)]


def mostrar_mapa(sala):
    
    print("\n=== Mapa da Sala ===")
    for indice_fileira, fileira in enumerate(sala, start=1):
        linha = " ".join(fileira)
        print(f"Fileira {indice_fileira:2}: {linha}")
    print()


def reservar_assento(sala, fileira, assento):

    try:
        if sala[fileira - 1][assento - 1] == "[ ]":
            sala[fileira - 1][assento - 1] = "[X]"
            print("✅ Assento reservado com sucesso!\n")
        else:
            print("❌ Erro: assento já está ocupado.\n")
    except IndexError:
        print("❌ Erro: fileira ou assento inválido.\n")


def cancelar_reserva(sala, fileira, assento):
    
    try:
        if sala[fileira - 1][assento - 1] == "[X]":
            sala[fileira - 1][assento - 1] = "[ ]"
            print("✅ Reserva cancelada com sucesso!\n")
        else:
            print("❌ Erro: este assento já está livre.\n")
    except IndexError:
        print("❌ Erro: fileira ou assento inválido.\n")


def menu_principal():
    
    sala = criar_sala(5, 6)

    while True:
        print("=== Sistema de Reservas de Cinema ===")
        print("1. Mostrar mapa de assentos")
        print("2. Reservar assento")
        print("3. Cancelar reserva")
        print("4. Sair")

        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            mostrar_mapa(sala)

        elif escolha == "2":
            try:
                entrada = input("Digite fileira e número do assento (ex: 2 4): ")
                fileira, assento = map(int, entrada.split())
                reservar_assento(sala, fileira, assento)
            except ValueError:
                print("❌ Erro: entrada inválida, use apenas números.\n")

        elif escolha == "3":
            try:
                entrada = input("Digite fileira e número do assento (ex: 2 4): ")
                fileira, assento = map(int, entrada.split())
                cancelar_reserva(sala, fileira, assento)
            except ValueError:
                print("❌ Erro: entrada inválida, use apenas números.\n")

        elif escolha == "4":
            print("👋 Programa encerrado. Obrigado por usar o Sistema de Reservas de Cinema.")
            break

        else:
            print("❌ Opção inválida. Tente novamente.\n")


if __name__ == "__main__":
    menu_principal()
