# Calculadora de PA e PG em Python

Projeto desenvolvido em Python para calcular termos específicos de uma **Progressão Aritmética (PA)** e de uma **Progressão Geométrica (PG)** diretamente pelo terminal.

---

## Funcionalidades

O programa oferece dois modos de operação para facilitar o cálculo de acordo com os dados que o usuário possui:

* **Modo SIMPLES:** O usuário informa os dois primeiros números da sequência ($a_1$ e $a_2$) e a posição desejada ($n$). O próprio programa calcula a razão automaticamente e encontra o termo.
* **Modo INTEIRA:** O usuário informa o primeiro termo ($a_1$), a razão ($r$ ou $q$) e a posição desejada ($n$) para obter o resultado direto.
* **Validações integradas:**
  * Aceita entradas em letras maiúsculas ou minúsculas.
  * Impede divisão por zero na Progressão Geométrica simples ($a_1 = 0$).
  * Permite realizar vários cálculos em sequência sem precisar reiniciar o programa.

---

## Fórmulas Utilizadas

* **Progressão Aritmética (PA):**
  $$a_n = a_1 + (n - 1) \cdot r$$

* **Progressão Geométrica (PG):**
  $$a_n = a_1 \cdot q^{(n - 1)}$$

---

## Como Executar

1. Certifique-se de ter o **Python 3** instalado na sua máquina.
2. Abra o terminal na pasta do projeto.
3. Execute o comando abaixo:

```bash
python main.py
