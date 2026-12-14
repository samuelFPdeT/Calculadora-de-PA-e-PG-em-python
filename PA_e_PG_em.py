while True:
    forma = input("Forma: simples ou inteira?: ").upper()

    if forma == "SIMPLES":
        print("Você escolheu SIMPLES")
        while True:
            tipo = input("Tipo: PG ou PA? ").upper()

            if tipo == "PA":
                print("Você escolheu PA")

                a = float(input("primeiro número da sequencia: "))
                b = float(input("segundo número da sequencia: "))
                n = float(input("Posição desejado: "))
                r = b-a
                print("número desejado:", a + ( n - 1 ) * r )
                
                break

            elif tipo == "PG":
                a = float(input("primeiro número da sequencia: "))
                b = float(input("segundo número da sequencia: "))
                n = float(input("Posição desejado: "))
              
                if a == 0:
                  print("Erro! O primeiro número não pode ser zero.")
                else:
                  q = b/a
                  print("Número desejado:", a * q ** (n - 1))   
                  break
            else:
                print("Tipo inválido!")
    
    elif forma == "INTEIRA":
        print("Você escolheu INTEIRA")
        while True:
            tipo = input("Tipo: PG ou PA? ").upper()

            if tipo == "PA":
                print("Você escolheu PA")

                a = float(input("Primeiro número da sequência: "))
                n = float(input("Posição desejado: "))
                r = float(input("Razão: "))

                print("O número desejado é:", a + (n - 1) * r)
                break

            elif tipo == "PG":
                print("Você escolheu PG")

                a = float(input("Primeiro número da sequência: "))
                q = float(input("Razão: "))
                n = float(input("Posição desejado: "))

                print("O número desejado é:", a * q ** (n - 1))
                break

            else:
                print("Tipo inválido!")
        

    else:
        print("Forma inválida!")
        continue

    continuar = input("Deseja fazer outra conta? (S/N): ").upper()

    if continuar == "N":
        print("Programa encerrado!")
        break
