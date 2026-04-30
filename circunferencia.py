print("""
       Bienvenido al sistema de circunferencia
      
.--.   .--.     ____    .-------.        .-''-.  ,---.   .--. 
|  | _/  /    .'  __ `. |  _ _   \     .'_ _   \ |    \  |  | 
| (`' ) /    /   '  \  \| ( ' )  |    / ( ` )   '|  ,  \ |  | 
|(_ ()_)     |___|  /  ||(_ o _) /   . (_ o _)  ||  |\_ \|  | 
| (_,_)   __    _.-`   || (_,_).' __ |  (_,_)___||  _( )_\  | 
|  |\ \  |  |.'   _    ||  |\ \  |  |'  \   .---.| (_ o _)  | 
|  | \ `'   /|  _( )_  ||  | \ `'   / \  `-'    /|  (_,_)\  | 
|  |  \    / \ (_ o _) /|  |  \    /   \       / |  |    |  | 
`--'   `'-'   '.(_,_).' ''-'   `'-'     `'-..-'  '--'    '--' 
                                                              
""")
area=0
peri=0
print("Area y périmetro de la circunferencia")
print("======================================")
print()
radio = float(input("Ingrese radio: "))
area = 3.14*radio*radio
peri = 2*3.14*radio
print("Mostrando Resultados")
print("Area    : ",area.__round__(2))
print("Perimetro    : ",peri.__round__(2))
while (True):
    try:
        op = int(input("Deseas continuar: SI=1 NO=0 "))
        if (op==0 or op==1):
            break
        else:
            print("Animal, solo ingresa 1 o 0")
    except:
        print("Caballerin, no letras")
    if (op==0):
        break
    print()
print("Ud a terminado el sistema")
print("Visitanos en www.karem.com")