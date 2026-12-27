# meal_total = 100
# tip = 15

# grand_total = meal_total + tip
# print(grand_total)

# Challenge

# 1. You and your friends just had dinner. Save the cost of the food to a variable called food_total.
# 2. Save the cost of the drinks to a separate variable called drinks_total.
# 3. Add them together and save the result to a variable called meal_total.
# 4. Print meal_total.
# 5. One friend didn't drink. Reduce drinks_total by whatever amount makes sense,
#    and print meal_total again. Did it update?

# ojo ali
# variables en python snake case -> separados por underscores 
# siempre descriptive: nada de x o y, or foo and bar. diga de que es eso y ya
# reserved words be print , if, assert, for - > tambien sabras porque te lanza error

#ahora si vamos con el challenge

food_total= 150

drinks_total= 30

meal_total= food_total + drinks_total

print(meal_total)

drinks_total=25

print(meal_total)

#no actualiza porque tenia que hacerse sin declarar la variable de nuevo en el paso 5, tenias que jjsut modify el code de la linea 25 que si pasando de 30 a 25,s in declarar, 
#porque si no, no actualiza con el valor nuevo ya que la declaracion del valor de la variable meal_total sucedio antes de asignar el value nuevo a drinks_total
