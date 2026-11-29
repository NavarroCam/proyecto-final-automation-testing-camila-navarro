# language: es
@ui @regression
Característica: Carrito de compras
  Como comprador
  Quiero agregar productos al carrito
  Para comprarlos después

  Antecedentes:
    Dado que inicié sesión como "standard_user"

  Escenario: Agregar un producto al carrito
    Cuando agrego "Sauce Labs Backpack" al carrito
    Entonces el contador del carrito muestra 1

  Escenario: Agregar varios productos al carrito
    Cuando agrego "Sauce Labs Backpack" al carrito
    Y agrego "Sauce Labs Bike Light" al carrito
    Entonces el contador del carrito muestra 2
