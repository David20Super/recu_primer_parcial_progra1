flag = True
lista_avistamientos = []
contador = 0
numero = ""


opcion = input("""
1-Cargar Avistamientos          
2-Reporte General          
3-menos del 8%
4-menos del 12%
5-menos del 18%
6-Zonas de alta densidad
7-Zonas de desindad critica
8-Zonas por encima del promedio Ecologico
9-Zonas de menor registro            
        : """)

# while len(lista_avistamientos) < 8:
#     if opcion == "1":
#         break
#     else:
#         opcion
#         print("primero necesitas cargar avistamientos.")

        
        
        
match opcion:
    case "1":
        while contador < 8:
    
            contador += 1
            ingreso = int(input(f"avistamientos de {contador}° zona de control: "))
            while ingreso < 1:
                ingreso = int(input(f"error, dato invalido: "))
            lista_avistamientos.append(ingreso)
    case "2":

     print(f""" 1°Zona: {lista_avistamientos[1]} avistamientos
                2°Zona: {lista_avistamientos[2]} avistamientos
                3°Zona: {lista_avistamientos[3]} avistamientos
                4°Zona: {lista_avistamientos[4]} avistamientos
                5°Zona: {lista_avistamientos[5]} avistamientos
                6°Zona: {lista_avistamientos[6]} avistamientos
                7°Zona: {lista_avistamientos[7]} avistamientos
                8°Zona: {lista_avistamientos[8]} avistamientos""")

        
    case "3":
        for i in range(len(lista_avistamientos)):
            (lista_avistamientos[i] * 8) / 100
            if 
    # case "4":
    # case "5":
    # case "6":
    # case "7":
    # case "8":
    # case "9":






  
  
    # for i in range(len(ingreso)):
    #     if ord(ingreso) > 48 or ord(ingreso) < 57:
    #             numero += ingreso
    #             print(numero)
            
        

    
    
