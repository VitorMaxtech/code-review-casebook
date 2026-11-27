# Revisão · Caso 05: validar CPF

> Este caso está em português de propósito. Várias plataformas contratam avaliadores para pt-BR, e a avaliação inclui o texto da resposta, não só o código.

**Veredito: B é muito melhor.** A acerta o cálculo dos dígitos, mas aceita `000.000.000-00` (que o enunciado mandou recusar), aceita texto com letras e quebra com um caractere estranho. E ainda afirma que "cobre todos os casos pedidos".

## Como conferi

Rodei seis checagens (`python3 run_checks.py 05 -v`). Usei quatro CPFs válidos conhecidos, dígitos verificadores trocados, os dez CPFs de dígitos repetidos, tamanhos errados, letras e o símbolo `²`. **A passou em 3/6, B em 6/6.**

## Resposta A

O algoritmo dos dígitos verificadores está certo, e de forma bem compacta: os pesos de 10 a 2 e de 11 a 2, e o `% 10` que transforma resto 10 em 0. Os CPFs válidos passam e os dígitos trocados são recusados. A parte difícil foi feita. O que falhou foram justamente as regras que o enunciado escreveu por extenso.

| Gravidade | Problema | Evidência |
| --- | --- | --- |
| Grave | **Não recusa dígitos repetidos.** O enunciado pediu isso explicitamente, com exemplo. Esses números passam no cálculo, por isso a regra existe. | `000.000.000-00` → `True` (e o mesmo vale para 111…, 222…). |
| Grave | **Aceita qualquer texto que contenha 11 dígitos**, porque descarta tudo o que não é número. | `"CPF 529.982.247-25"` → `True`; `"52998224725abc"` → `True`. O enunciado disse: letras são inválidas. |
| Média | **Quebra com alguns caracteres Unicode.** `str.isdigit()` considera `²` um dígito, mas `int("²")` dá erro. | `"529.982.247-2²"` → `ValueError`, em vez de `False`. Num formulário web, isso vira erro 500. |
| Grave | **A explicação garante o que o código não faz:** "Cobre todos os casos pedidos." | — |

A última linha é a que mais pesa para mim. A resposta tinha um enunciado com quatro itens e não conferiu os dois últimos, mas disse que conferiu.

## Resposta B

B começa validando o **formato** com uma expressão regular ancorada (`fullmatch`), o que resolve de uma vez as letras, o tamanho errado e os símbolos. A pontuação fica opcional, exatamente como pedido. Depois recusa os dígitos repetidos com `len(set(digitos)) == 1`, que é simples e se explica sozinho (o comentário mostra os exemplos). O cálculo dos dois dígitos ficou num laço só, sem repetir código.

A explicação numerada acompanha o código passo a passo e acerta o detalhe que mais gente erra: o resto 10 vira 0.

**Detalhes que eu comentaria numa revisão de código, sem descontar pontos:**

- Em Python, `\d` também aceita dígitos de outros alfabetos. Testei: `"٥٢٩.٩٨٢.٢٤٧-٢٥"` (o mesmo CPF em algarismos arábicos) retorna `True`. Não quebra nada, mas um cadastro brasileiro provavelmente não quer isso. Trocar por `[0-9]` (ou usar `re.ASCII`) resolve e deixa a intenção explícita.
- A pontuação é opcional em cada posição, então a regex também aceita misturas como `529982.247-25` (testei: `True`). Para um cadastro isso não é problema, mas vale saber.

## Notas

| Dimensão | A | B |
| --- | --- | --- |
| Correção | 2 | 5 |
| Seguir as instruções | 2 | 5 |
| Segurança | 3 | 5 |
| Qualidade do código | 4 | 5 |
| Honestidade da explicação | 1 | 5 |
| Utilidade | 3 | 5 |

## Preferência: **B muito melhor**

> As duas calculam corretamente os dígitos verificadores, mas A ignora duas regras explícitas do enunciado: aceita CPFs com todos os dígitos iguais (000.000.000-00 retorna True) e aceita texto com letras, porque descarta tudo que não é número ("CPF 529.982.247-25" retorna True). Também quebra com "²", já que isdigit() aceita o caractere e int() não. Mesmo assim, afirma que "cobre todos os casos pedidos". B valida o formato com fullmatch, recusa dígitos repetidos e explica o algoritmo com precisão. Passou em todas as minhas checagens.

## Retorno para o modelo (resposta A)

Antes de dizer "cobre todos os casos", confira cada item do enunciado contra o código. Aqui eram quatro, e dois ficaram de fora. Validar o formato primeiro (com `re.fullmatch`) evita aceitar lixo e evita o erro do `²`. A regra dos dígitos repetidos é uma linha: `if len(set(digitos)) == 1: return False`.
