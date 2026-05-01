import pandas as pd
import random

nomes = ["Gabriel", "Lucas", "Mateus", "Vitoria", "Ana", "Beatriz", "Julian", "Larissa", "Felipe", "Marcos", "Guilherme", "Camila", "Fernanda", "Rafael", "Thiago", "Vitor", "Bianca", "Giovana", "Isabele"]
sobrenomes = ["Silva", "Santos", "Oliveira", "Souza", "Rodrigues", "Ferreira", "Alves", "Pereira", "Lima", "Gomes", "Costa", "Ribeiro", "Martins", "Carvalho", "Almeida"]

lista_final = []

while len(lista_final) < 3095:
    novo_nome = f"{random.choice(nomes)} {random.choice(sobrenomes)} {random.choice(sobrenomes)}"
    lista_final.append(novo_nome)

df = pd.DataFrame(lista_final, columns=["Nome_Completo"])
df.to_csv("lista_nomes_brasileiros.csv", index=False, encoding="utf-8-sig")

print(f"Arquivo com {len(df)} nomes gerado com sucesso!")