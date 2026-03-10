paciente = {}

paciente["nome"] = input("Qual o seu nome: ")
paciente["idade"] = int(input("Quantos anos você tem:  "))
paciente["peso"] = float(input("Digite o seu peso(kg): "))
paciente["altura"] = float(input("Digite a sua altura(m): "))

imc = paciente["peso"] / (paciente["altura"] ** 2)

paciente["imc"] = imc

print("\n Dados")
print("Nome: ", paciente["nome"])
print("Idade: ", paciente["idade"])
print("Peso: ", paciente["peso"])
print("Altura: ", paciente["altura"])
print("Altura: ", round(paciente["altura"], 2))