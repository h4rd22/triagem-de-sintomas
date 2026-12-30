# Alexandre Davison

FEBRE_MODERADA = 37.5
FEBRE_ALTA = 39.0


def ler_numero(pergunta, minimo, maximo, tipo=float):
    while True:
        try:
            valor = tipo(input(pergunta).replace(",", "."))
        except ValueError:
            print("Digite um número válido")
            continue
        if minimo <= valor <= maximo:
            return valor
        print(f"Digite um valor entre {minimo} e {maximo}")


def classificar_febre(temp):
    if temp >= FEBRE_ALTA:
        return "Febre alta (atenção urgente)"
    elif temp >= FEBRE_MODERADA:
        return "Febre moderada (observação)"
    else:
        return "Temperatura normal"


def classificar_dor_cabeca(escala):
    if escala >= 8:
        return "Dor de cabeça intensa (consulta médica recomendada)"
    elif escala >= 5:
        return "Dor de cabeça moderada (repouso recomendado)"
    elif escala >= 1:
        return "Dor de cabeça leve (autocuidado)"
    else:
        return "Sem dor de cabeça"


def classificar_tosse(tosse):
    if tosse == "seca":
        return "Tosse seca (hidratação e observação)"
    elif tosse == "com catarro":
        return "Tosse com catarro (possível infecção; observar evolução)"
    else:
        return "Sem tosse"


def perguntar_tosse():
    while True:
        resposta = input("Tosse? (nao, seca ou com catarro): ").strip().lower()
        if resposta in ("nao", "não"):
            return None
        if resposta == "catarro":
            return "com catarro"
        if resposta in ("seca", "com catarro"):
            return resposta
        print("Responda nao, seca ou com catarro")


def diagnostico_combinado(temp, dor, tosse):
    urgente = False
    observacao = False
    sinais = []

    if temp >= FEBRE_ALTA:
        urgente = True
        sinais.append("febre alta")
    elif temp >= FEBRE_MODERADA:
        observacao = True
        sinais.append("febre moderada")

    if dor >= 8:
        urgente = True
        sinais.append("dor de cabeça intensa")
    elif dor >= 5:
        observacao = True
        sinais.append("dor de cabeça moderada")
    elif dor >= 1:
        sinais.append("dor de cabeça leve")

    if tosse == "com catarro":
        observacao = True
        sinais.append("tosse com catarro")
    elif tosse == "seca":
        sinais.append("tosse seca")

    if urgente:
        return "Sinais que exigem atenção urgente: " + ", ".join(sinais) + ". Procure atendimento médico."
    if observacao:
        return "Sintomas que pedem observação e possível consulta: " + ", ".join(sinais) + "."
    if sinais:
        return "Sintomas leves: " + ", ".join(sinais) + ". Autocuidado e monitoramento."
    return "Nenhum sintoma relevante detectado."


def recomendacoes(temp, dor, tosse):
    recs = []

    if temp >= FEBRE_ALTA:
        recs.append("Febre alta: procurar um médico ou serviço de emergência imediatamente.")
    elif temp >= FEBRE_MODERADA:
        recs.append("Febre moderada: repouso, hidratação e acompanhar por 24 a 48 h.")

    if dor >= 8:
        recs.append("Dor intensa: procurar avaliação médica e evitar automedicação.")
    elif dor >= 5:
        recs.append("Dor moderada: repouso; analgésico só com orientação profissional.")
    elif dor >= 1:
        recs.append("Dor leve: repouso e hidratação.")

    if tosse == "seca":
        recs.append("Tosse seca: hidratação, umidificar o ambiente e observar por 48 h.")
    elif tosse == "com catarro":
        recs.append("Tosse com catarro: se durar mais de 48 a 72 h ou piorar, procurar um médico.")

    recs.append("Piora súbita, falta de ar, confusão ou dor intensa: procurar emergência imediatamente.")
    return recs


def gerar_relatorio(nome, idade, temp, dor, tosse):
    print("\n--- Relatório de Triagem ---")
    print("Nome:", nome if nome else "Não informado")
    print("Idade:", idade)
    print("\nFebre:", classificar_febre(temp))
    print("Dor de cabeça:", classificar_dor_cabeca(dor))
    print("Tosse:", classificar_tosse(tosse))
    print("\n" + diagnostico_combinado(temp, dor, tosse))
    print("\nRecomendações:")
    for rec in recomendacoes(temp, dor, tosse):
        print("-", rec)
    print("\nEsta é só uma orientação preliminar. O diagnóstico é de um profissional de saúde.")


def main():
    nome = input("Nome: ").strip()
    idade = ler_numero("Idade: ", 0, 120, int)
    temp = ler_numero("Temperatura corporal em °C (ex: 37.8): ", 30, 45)
    dor = ler_numero("Intensidade da dor de cabeça (0 a 10): ", 0, 10, int)
    tosse = perguntar_tosse()
    gerar_relatorio(nome, idade, temp, dor, tosse)


if __name__ == "__main__":
    main()
