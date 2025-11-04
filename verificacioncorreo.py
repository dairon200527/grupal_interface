import re

correo=input("ingrese su correo weon ")
validacionarroba= r"@"
validacionpunto=r"[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
validacionnombrer="^[a-zA-Z0-9._%+-]+" 

#con el re.match me verifica si las condiciones son validas y eso ya define si va por el if o el else 
# Validamos cada parte por separado
if not re.search(validacionnombrer, correo):
    print("el nombre no es valido vrou")
elif not re.search(validacionarroba, correo):
    print(" le falta el aroba vrou'@'.")
elif not re.search(validacionpunto, correo):
    print("le falta el punto vrou")
else:
    usuario = correo.split("@")[0] #el split divide la cadena en partes y el [0] me tree el primer elemento de la cadena
    print(f"epa usuario valido: {usuario}")

