"""Uma calculadora simples que fiz para praticar Python no terminal."""


def calcular(numero1, numero2, operacao):
    """Retorna o resultado da operação escolhida."""
    if operacao == "1":
        return numero1 + numero2
    if operacao == "2":
        return numero1 - numero2
    if operacao == "3":
        return numero1 * numero2
    if operacao == "4":
        if numero2 == 0:
            raise ValueError("Não é possível dividir por zero.")
        return numero1 / numero2
    raise ValueError("Operação inválida.")


def main():
    while True:
        print("\n=== Calculadora ===")
        print("1 - Somar")
        print("2 - Subtrair")
        print("3 - Multiplicar")
        print("4 - Dividir")
        print("0 - Sair")

        operacao = input("Escolha uma opção: ").strip()

        if operacao == "0":
            print("Até mais!")
            break

        if operacao not in ("1", "2", "3", "4"):
            print("Opção inválida. Escolha de 0 a 4.")
            continue

        try:
            numero1 = float(input("Primeiro número: ").replace(",", "."))
            numero2 = float(input("Segundo número: ").replace(",", "."))
        except ValueError:
            print("Digite números válidos, como 10 ou 2,5.")
            continue

        try:
            resultado = calcular(numero1, numero2, operacao)
            print(f"Resultado: {resultado:g}")
        except ValueError as erro:
            print(erro)


if __name__ == "__main__":
    main()
