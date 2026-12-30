# Triagem de sintomas

Faz cinco perguntas (nome, idade, temperatura, dor de cabeça e tosse) e devolve um relatório com o nível de atenção e o que fazer.

```
Febre: Febre moderada (observação)
Dor de cabeça: Dor de cabeça moderada (repouso recomendado)
Tosse: Tosse seca (hidratação e observação)

Sintomas que pedem observação e possível consulta: febre moderada, dor de cabeça moderada, tosse seca.
```

> É um exercício de programação. As faixas são simplificadas, não foram validadas por profissionais de saúde e não substituem uma consulta.

```bash
python triagem.py
python -m unittest -v
```

## Regras

| | Leve | Observação | Urgente |
|---|---|---|---|
| Temperatura | | 37,5 °C ou mais | 39 °C ou mais |
| Dor de cabeça | 1 a 4 | 5 a 7 | 8 a 10 |
| Tosse | seca | com catarro | |

O sinal mais grave define o resultado. Uma resposta inválida, como letra no lugar de número, faz a pergunta de novo.

A primeira versão tinha um buraco entre 38,9 e 39: quem digitasse 38,95 recebia "temperatura normal". Hoje existe um teste só para os limites de cada faixa.
