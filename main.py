"""
Análise de Filmes e Séries — projeto de dados em Python
Ana Catharina (cath-coder) — Bacharelado em IA, PIT

O que o script faz:
1. Lê o arquivo dados.csv com pandas
2. Limpa os dados (tira espaços e valores vazios)
3. Responde perguntas: melhor avaliado, média por gênero, por tipo, por plataforma
4. Gera 2 gráficos em PNG: nota média por gênero e quantidade por plataforma

Para rodar:
    pip install pandas matplotlib
    python main.py
"""

import pandas as pd
import matplotlib.pyplot as plt

# 1. Ler os dados
df = pd.read_csv("dados.csv")

# 2. Limpeza básica
df["titulo"] = df["titulo"].str.strip()
df = df.dropna(subset=["nota", "genero", "tipo"])

print(f"Total de títulos: {len(df)}")
print(f"Filmes: {(df['tipo'] == 'Filme').sum()} | Séries: {(df['tipo'] == 'Série').sum()}")
print()

# 3. Melhor avaliado
melhor = df.sort_values("nota", ascending=False).iloc[0]
print(f"🏆 Melhor avaliado: {melhor['titulo']} ({melhor['tipo']}) — nota {melhor['nota']}")
print(f"Nota média geral: {df['nota'].mean():.2f}")
print()

# 4. Média por gênero
print("📊 Nota média por gênero:")
print(df.groupby("genero")["nota"].mean().sort_values(ascending=False).round(2))
print()

# 5. Média por tipo
print("📊 Nota média por tipo:")
print(df.groupby("tipo")["nota"].mean().round(2))
print()

# 6. Quantidade por plataforma
print("📊 Quantidade por plataforma:")
print(df["plataforma"].value_counts())
print()

# 7. Gráfico 1: nota média por gênero
media_genero = df.groupby("genero")["nota"].mean().sort_values()
plt.figure(figsize=(8, 4))
media_genero.plot(kind="barh", color="#ec5f8f")
plt.title("Nota média por gênero")
plt.xlabel("Nota média")
plt.tight_layout()
plt.savefig("grafico_nota_por_genero.png")
plt.close()

# 8. Gráfico 2: quantidade por plataforma
plt.figure(figsize=(8, 4))
df["plataforma"].value_counts().plot(kind="bar", color="#b08a2e")
plt.title("Quantidade de títulos por plataforma")
plt.ylabel("Quantidade")
plt.tight_layout()
plt.savefig("grafico_por_plataforma.png")
plt.close()

print("✅ Gráficos salvos: grafico_nota_por_genero.png e grafico_por_plataforma.png")
