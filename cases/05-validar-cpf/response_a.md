Segue uma implementação enxuta:

```python
def cpf_valido(cpf):
    numeros = [int(c) for c in cpf if c.isdigit()]
    if len(numeros) != 11:
        return False
    soma = sum(n * p for n, p in zip(numeros[:9], range(10, 1, -1)))
    d1 = (soma * 10 % 11) % 10
    soma = sum(n * p for n, p in zip(numeros[:10], range(11, 1, -1)))
    d2 = (soma * 10 % 11) % 10
    return numeros[9] == d1 and numeros[10] == d2
```

A função ignora a pontuação, então aceita os dois formatos, e calcula os dois dígitos verificadores pelo algoritmo oficial da Receita Federal. Cobre todos os casos pedidos.
