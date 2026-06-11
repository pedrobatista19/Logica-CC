import csv

# Lista
candidatos = []

# Lendo o arquivo CSV (certifique-se de que o arquivo 'candidatos.csv' está na mesma pasta)
with open('candidatos.csv', mode='r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        # Convertendo idade e experiência para inteiros para permitir as comparações lógicas
        row['idade'] = int(row['idade'])
        row['exp'] = int(row['exp'])
        candidatos.append(row)

print("="*50)
print("TRIAGEM - DATARECRUIT AI")
print("="*50)

# Desafio 1: Triagem de Qualificação Técnica (Operador E)
# Regra: Exibir candidatos que possuem maioridade legal E possuem curso técnico completo.
print("\n--- DESAFIO 1: Maioridade E Curso Técnico Completo ---")
for c in candidatos:
    if c["idade"] >= 18 and c["tecnico"] == "Sim":
        print(f"ID: {c['id']} | Nome: {c['nome']}")


# Desafio 2: Expansão de Talentos Internacionais
# Regra: Exibir candidatos que tragam maturidade profissional (mínimo 3 anos de experiência) OU que possuam domínio da língua inglesa.
print("\n--- DESAFIO 2: Experiência >= 3 anos OU Inglês ---")
for c in candidatos:
    if c["exp"] >= 3 or c["ingles"] == "Sim":
        print(f"ID: {c['id']} | Nome: {c['nome']}")

# Desafio 3: Filtro de Potencial Jovem
# Regra: Exibir candidatos com menos de 25 anos que já possuam alguma qualificação (curso técnico OU experiência mínima de 1 ano).
print("\n--- DESAFIO 3: Idade < 25 E (Técnico OU Exp >= 1 ano) ---")
for c in candidatos:
    if c["idade"] < 25 and (c["tecnico"] == "Sim" or c["exp"] >= 1):
        print(f"ID: {c['id']} | Nome: {c['nome']}")

# Desafio 4: Classificação Salarial
# Regra: SE o candidato tiver Experiência > 5 anos, exiba SÊNIOR. SENÃO, exiba JÚNIOR.
print("\n--- DESAFIO 4: Classificação JÚNIOR / SÊNIOR ---")
for c in candidatos:
    if c["exp"] > 5:
        print(f"Nome: {c['nome']} | Categoria: SÊNIOR")
    else:
        print(f"Nome: {c['nome']} | Categoria: JÚNIOR")