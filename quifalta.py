def quifalta(llista):
    #funció que ens retorna els nombres que falten d'una llista de 1 a 9

    r = []

    for i in range(1,10):
        try:
            llista.index(i)
            print(i, "present")
        except ValueError:
            print(i, "no preset")
            r.append(i)
            print(r)
    return r

def troba(e1,e2,e3):
    #funció que ens retorna els nombres que falten d'una llista de 1 a 9

    
    return r

fila =  [3,4,6,7,8,7]
columna =  [3,6,7,8,]
grup =  [3,4,6,7,8,1]

e1 = quifalta(fila)
e2 = quifalta(columna)
e3 = quifalta(grup)

troba(e1,e2,e3)

print("falten els elements: ", elementsQueFalten)
