# language: es
@ui @smoke
Característica: Login en SauceDemo
  Como usuario registrado
  Quiero iniciar sesión con mis credenciales
  Para acceder al inventario de productos

  Antecedentes:
    Dado que estoy en la página de login

  Escenario: Login exitoso con credenciales válidas
    Cuando ingreso el usuario "standard_user" y la clave "secret_sauce"
    Entonces veo la página de inventario

  Esquema del escenario: Login fallido: <caso>
    Cuando ingreso el usuario "<usuario>" y la clave "<clave>"
    Entonces veo el mensaje de error "<mensaje>"

    Ejemplos:
      | caso                   | usuario         | clave        | mensaje                            |
      | credenciales inválidas | usuario_malo    | clave_mala   | Username and password do not match |
      | usuario bloqueado      | locked_out_user | secret_sauce | this user has been locked out      |
      | clave vacía            | standard_user   |              | Password is required               |
