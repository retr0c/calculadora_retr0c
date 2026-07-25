"""
def primer_digito(texto,pos_caracter):
    if pos_caracter == len(texto):
        return "",0 #mejor none? y comparar en la fn principal
    if texto[pos_caracter].isdigit():
        return texto[pos_caracter], pos_caracter
    return primer_digito(texto,pos_caracter+1)

def ultimo_digito(texto,pos_caracter):
    if pos_caracter == -1*len(texto):
        return "",0 #mejor none? y comparar en la fn principal
    if texto[pos_caracter].isdigit():
        return texto[pos_caracter], len(texto) + pos_caracter
    return ultimo_digito(texto,pos_caracter-1)

def primer_ultimo_digito(l_textos,pos_lista,resultado):
    if pos_lista == len(l_textos):
        return resultado
    primer_d, posiciond = primer_digito(l_textos[pos_lista],0)
    ultimo_d, posicionu = ultimo_digito(l_textos[pos_lista],-1)
    
    if primer_d and ultimo_d and posiciond != posicionu:
        print(f"digitos y sus posiciones primerd: {primer_d}, posicion: {posiciond}. ultimod: {ultimo_d}, posicion: {posicionu}")
        resultado.append(primer_d+ultimo_d)
    return primer_ultimo_digito(l_textos,pos_lista+1,resultado)

entrada = ["abc7x3t4z", "def23", "hello", "9a1b2", "g5h"]
print(primer_ultimo_digito(entrada,0,[]))
"""
