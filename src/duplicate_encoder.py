def duplicate_encoder(texto):
    palabra = texto.lower()
    letras_en_texto={}
    palabra_encriptada=""
    if texto=="":
        return ""
    for caracter in palabra:
        if caracter in letras_en_texto:
            letras_en_texto[caracter]=")"
        else:
            letras_en_texto[caracter]="("
    for caracter in palabra:
        palabra_encriptada = palabra_encriptada + letras_en_texto[caracter]
    return palabra_encriptada