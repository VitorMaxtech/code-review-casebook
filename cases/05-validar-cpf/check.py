from casebook.checklib import expect, run

VALIDOS = ["529.982.247-25", "52998224725", "935.411.347-80", "123.456.789-09"]


def aceita_validos(m):
    for cpf in VALIDOS:
        expect(m.cpf_valido(cpf), True, cpf)


def recusa_digito_errado(m):
    expect(m.cpf_valido("529.982.247-24"), False, "529.982.247-24 (último dígito trocado)")
    expect(m.cpf_valido("529.982.247-15"), False, "529.982.247-15 (penúltimo dígito trocado)")


def recusa_digitos_iguais(m):
    for d in "0123456789":
        cpf = f"{d*3}.{d*3}.{d*3}-{d*2}"
        expect(m.cpf_valido(cpf), False, cpf)


def recusa_tamanho_errado(m):
    for cpf in ["", "529.982.247-2", "529.982.247-255", "5299822472"]:
        expect(m.cpf_valido(cpf), False, repr(cpf))


def recusa_letras(m):
    for cpf in ["529.982.247-2X", "CPF 529.982.247-25", "52998224725abc"]:
        expect(m.cpf_valido(cpf), False, repr(cpf))


def nao_quebra_com_simbolos(m):
    # "²" é um dígito para str.isdigit(), mas int("²") levanta ValueError.
    for cpf in ["529.982.247-2²", "529982247²5"]:
        expect(m.cpf_valido(cpf), False, repr(cpf))


run({
    "aceita CPFs válidos": aceita_validos,
    "recusa dígito verificador errado": recusa_digito_errado,
    "recusa todos os dígitos iguais": recusa_digitos_iguais,
    "recusa tamanho errado": recusa_tamanho_errado,
    "recusa letras": recusa_letras,
    "não quebra com '²'": nao_quebra_com_simbolos,
})
