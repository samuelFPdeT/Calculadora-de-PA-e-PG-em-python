while True:
    forma = input("Forma: Pelo Termo ou Pela Razão?: ").upper()

    if forma in ["PELO TERMO", "TERMO"]:
        print("Você escolheu PELO TERMO")
        while True:
            tipo = input("Tipo: PG ou PA? ").upper()

            if tipo == "PA":
                print("Você escolheu PA")

                a = float(input("primeiro número da sequencia: "))
                b = float(input("segundo número da sequencia: "))
                n = int(input("Posição desejado: "))
                r = b-a
                print("número desejado:", a + ( n - 1 ) * r )
                
                break

            elif tipo == "PG":
                a = float(input("primeiro número da sequencia: "))
                b = float(input("segundo número da sequencia: "))
                n = int(input("Posição desejado: "))
              
                if a == 0:
                  print("Erro! O primeiro número não pode ser zero.")
                else:
                  q = b/a
                  print("Número desejado:", a * q ** (n - 1))   
                  break
            else:
                print("Tipo inválido!")
    
    elif forma in ["PELA RAZÃO", "RAZÃO", "RAZAO","PELA RAZAO"]:
        print("Você escolheu PELA RAZÃO")
        while True:
            tipo = input("Tipo: PG ou PA? ").upper()

            if tipo == "PA":
                print("Você escolheu PA")

                a = float(input("Primeiro número da sequência: "))
                r = float(input("Razão: "))
                n = int(input("Posição desejado: "))

                print("O número desejado é:", a + (n - 1) * r)
                break

            elif tipo == "PG":
                print("Você escolheu PG")

                a = float(input("Primeiro número da sequência: "))
                q = float(input("Razão: "))
                n = int(input("Posição desejado: "))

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
