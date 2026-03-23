def saludar(nombre):
    return f"¡Hola, {nombre}! Bienvenido al sistema de cálculo de calificaciones."
def calcular_promedio(nota1, nota2, nota3):
  suma_notas = nota1 + nota2 + nota3
  promedio = suma_notas / 3
  return promedio
print("Sistema para calcular su calificación final en la materia de Matemáticas")
nombre = input("Por favor, ingresa tu nombre: ")
print(saludar(nombre))
print("Ingresa las tres notas para calcular el promedio:")
nota_uno = float(input("Nota 1: Primer parcial: "))
if nota_uno < 0 or nota_uno > 10:
    print("La nota debe estar entre 0 y 10. Por favor, ingresa una nota válida.")
    nota_uno = float(input("Nota 1: Primer parcial: "))
nota_dos = float(input("Nota 2: Segundo parcial: "))
if nota_dos < 0 or nota_dos > 10:
    print("La nota debe estar entre 0 y 10. Por favor, ingresa una nota válida.")
    nota_dos = float(input("Nota 2: Segundo parcial: "))
nota_tres = float(input("Nota 3: Prueba Final: "))
if nota_tres < 0 or nota_tres > 10:
    print("La nota debe estar entre 0 y 10. Por favor, ingresa una nota válida.")
    nota_tres = float(input("Nota 3: Prueba Final: "))
resultado_promedio = calcular_promedio(nota_uno, nota_dos, nota_tres)
print(f"Estimado {nombre}, el promedio de las notas es: {resultado_promedio:.2f}")
if resultado_promedio >= 7.00:
    print(f"¡Felicidades, {nombre}! Has aprobado la materia de Matemáticas.")
else:
    print(f"Lo siento, {nombre}, no has aprobado la materia de Matemáticas. Estudia más para la próxima vez.")
    