def main():
    v_numero_digitado = input("Digite um número romano ou arábico: ").strip()
    
    if not v_numero_digitado:
        print("Erro: Você não digitou nada.")
        input("Pressione Enter para sair...")
        return
    
    if v_numero_digitado.isdigit():
        fct_cnvt_to_roman(v_numero_digitado)
    elif all(c in 'IVXLCDMivxlcdm' for c in v_numero_digitado):
        fct_cnvt_to_arabic(v_numero_digitado)
    else:
        print("Erro: Entrada inválida. Digite um número arábico (ex: 12) ou romano (ex: XII).")
        input("Pressione Enter para sair...")

def fct_cnvt_to_roman(a_numero_arabico):
    """Converter número arábico para romano"""
    numero = int(a_numero_arabico)
    
    valores = [
        (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
        (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
        (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
    ]
    
    resultado = ''
    for valor, simbolo in valores:
        while numero >= valor:
            resultado += simbolo
            numero -= valor
    
    print(f"{a_numero_arabico} em romano é: {resultado}")
    input("Pressione Enter para sair...")


def fct_cnvt_to_arabic(a_numero_romano):
    """Converter número romano para arábico"""
    valores = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
    }
    
    numero = 0
    romano = a_numero_romano.upper()
    
    for i in range(len(romano)):
        if i + 1 < len(romano) and valores[romano[i]] < valores[romano[i + 1]]:
            numero -= valores[romano[i]]
        else:
            numero += valores[romano[i]]
    
    print(f"{a_numero_romano} em arábico é: {numero}")
    input("Pressione Enter para sair...")

if __name__ == '__main__':
    main()