```python
import re

def cpf_valido(cpf: str) -> bool:
    if not re.fullmatch(r"\d{3}\.?\d{3}\.?\d{3}-?\d{2}", cpf.strip()):
        return False
    digitos = [int(d) for d in re.sub(r"\D", "", cpf)]
    if len(set(digitos)) == 1:
        return False  # 000.000.000-00, 111.111.111-11...
    for tamanho in (9, 10):
        pesos = range(tamanho + 1, 1, -1)
        soma = sum(d * p for d, p in zip(digitos[:tamanho], pesos))
        if digitos[tamanho] != soma * 10 % 11 % 10:
            return False
    return True
```

Como funciona:

1. A expressão regular aceita só os dois formatos pedidos (pontuação opcional, nada além disso).
2. CPFs com todos os dígitos iguais são recusados antes do cálculo.
3. O laço calcula o primeiro dígito com pesos de 10 a 2 e o segundo com pesos de 11 a 2. O `% 10` no fim transforma o resto 10 em 0, como manda a regra.
