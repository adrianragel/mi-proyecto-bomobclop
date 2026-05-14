Algoritmo CalculadoraSimple
    Escribir "Elige: 1 (Suma), 2 (Resta), 3 (Multiplica), 4 (Divide)"
    Leer operacio
	Escribir lista_de_expresiones
    
    Escribir "Escribe el primer número:"
    Leer n1
    Escribir "Escribe el segundo número:"
    Leer n2
    
    Si operacion = 1 Entonces
        Escribir "Resultado: ", n1 + n2
    FinSi
    Si operacion = 2 Entonces
        Escribir "Resultado: ", n1 - n2
    FinSi
    Si operacion = 3 Entonces
        Escribir "Resultado: ", n1 * n2
    FinSi
    Si operacion = 4 Entonces
        Si n2 <> 0 Entonces
            Escribir "Resultado: ", n1 / n2
        Sino
            Escribir "No puedes dividir entre cero"
        FinSi
    FinSi
FinAlgoritmo