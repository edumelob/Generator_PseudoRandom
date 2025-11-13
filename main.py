from generator import PseudoRandomGenerator

def main():
    print("🎲 GERADOR PSEUDOALEATÓRIO (LCG) 🎲")

    seed = int(input("Digite uma semente inicial (ex: 123): "))
    prg = PseudoRandomGenerator(seed)

    while True:
        print("\n1 - Gerar número inteiro")
        print("2 - Gerar número entre 0 e 1")
        print("3 - Trocar semente")
        print("4 - Sair")

        option = input("Escolha uma opção: ")

        if option == "1":
            print(f"Número gerado: {prg.next_int()}")

        elif option == "2":
            print(f"Número gerado: {prg.next_float()}")

        elif option == "3":
            new_seed = int(input("Nova semente: "))
            prg.set_seed(new_seed)
            print("Semente alterada!")

        elif option == "4":
            print("Encerrando...")
            break

        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main()
