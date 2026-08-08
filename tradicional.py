def convert_to_snake_case(pascal_or_camel_cased_string):
    # 1. Creamos el contenedor vacío para ir guardando las letras
    snake_cased_char_list = []
    
    # 2. Recorremos el texto carácter por carácter
    for char in pascal_or_camel_cased_string:
        # Aduana: Si la letra actual es Mayúscula...
        if char.isupper():
            # Le pegamos un guion bajo al frente y la hacemos minúscula
            converted_character = '_' + char.lower()
            # La metemos al fondo de nuestra lista
            snake_cased_char_list.append(converted_character)
        # De lo contrario (si ya era minúscula)...
        else:
            # La metemos directa al carrito sin cambiarle nada
            snake_cased_char_list.append(char)
            
    # 3. Fusionamos los caracteres sueltos con pegamento invisible
    snake_cased_string = ''.join(snake_cased_char_list)
    # 4. Podamos el guion bajo sobrante si el texto iniciaba con Mayúscula
    clean_snake_cased_string = snake_cased_string.strip('_')
    
    # 5. Devolvemos el texto final purificado
    return clean_snake_cased_string

def main():
    print(convert_to_snake_case('aLongAndComplexString'))

main()
