#Funciones extras de la aplicacion users

import random #Generador de codigo random
import string

#Genera un codigo de 6 digitos, un string con letras mayuculas que puede incluir numeros y letras
def code_generator(size=6, chars=string.ascii_uppercase + string.digits):
    return ''.join(random.choice(chars) for _ in range(size))