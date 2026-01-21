# Esse programa apaga sua tela por 5 segundos assim que vc roda-lo! 

import os
import time
import platform

sistema = platform.system()

if sistema == "windows":
    comando_limpar = "cls"

else:
    comando_limpar = "clear"

os.system(comando_limpar)

time.sleep(5)

os.system(comando_limpar)


print("Tela voltou ao normal..")
