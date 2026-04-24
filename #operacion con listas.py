#operacion con listas
#marisol
 
frutas = ["manzana", "pera", "uva", "mango"]
 
print(frutas[0])
print(frutas[-1])
 
frutas[1] = "naranja" #notificacion de posicion 1
frutas.append("kiwi") #Agrega al final
frutas.insert(1, "fresa") #Insertar en posicion 1
frutas.remove("uva") #Eliminar la 1ra.
frutas.pop(0) #Eliminar y retornar el indice