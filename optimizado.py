def convert_to_snake_case(pascal_or_camel_cased_string):
    # COMPRENSIÓN DE LISTAS CON CONDICIONAL EN LÍNEA
    # Metemos el ciclo for, el if y el else adentro de los mismos corchetes
    snake_cased_char_list = [
        '_' + char.lower() if char.isupper() else char
        for char in pascal_or_camel_cased_string
    ]
    
    # ENCADENAMIENTO DE MÉTODOS
    # Pegamos los caracteres y podamos las orillas en un solo paso directo
    return ''.join(snake_cased_char_list).strip('_')

def main():
    print(convert_to_snake_case('aLongAndComplexString'))

main()
