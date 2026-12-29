
# Análise de Filmes e Séries 🎬📊

Projeto de análise de dados em Python, com pandas, matplotlib e Streamlit.

## O que ele faz

- Lê uma base de filmes e séries em CSV
- Limpa os dados
- Responde: qual o melhor avaliado, a nota média por gênero, por tipo e a quantidade por plataforma
- Gera 2 gráficos em PNG
- Dashboard interativo com Streamlit: filtros por tipo, gênero, plataforma e nota mínima
- Recomendador: escolha um título que você gostou e veja outros parecidos, do mesmo gênero e com nota alta

## Como rodar o script

```bash
pip install -r requirements.txt
python main.py
```

## Como rodar o dashboard

```bash
pip install -r requirements.txt
streamlit run app.py
```

Depois abre o endereço que aparecer no terminal, geralmente http://localhost:8501

## Arquivos

- `main.py` — script principal da análise
- `dados.csv` — base com 20 filmes e séries (título, tipo, gênero, ano, nota, duração e plataforma)
- `requirements.txt` — pandas e matplotlib
- `grafico_nota_por_genero.png` — gerado ao rodar
- `grafico_por_plataforma.png` — gerado ao rodar

## Resultados

- Melhor avaliado: Breaking Bad (Série) — nota 9.5
- Nota média geral: 8.63
- Gênero com maior nota média: Fantasia — 8.85
- Plataforma com mais títulos: Netflix — 9

![Nota média por gênero](grafico_nota_por_genero.png)
![Quantidade por plataforma](grafico_por_plataforma.png)

## Próximos passos

- [x] Dashboard com Streamlit e recomendador (app.py)
- [ ] Adicionar mais títulos na base
- [ ] Analisar nota média por ano
- [ ] Criar um filtro por plataforma no terminal
