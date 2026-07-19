# SISTEMA DE GESTIÓN DE RESTAURANTE
 
## Datos del Estudiante
 
Nombre completo: Evelyn Patricia Montes Quinatoa 
 
## Descripción del Sistema
 
Este proyecto es una aplicación de consola diseñada para gestionar la información de un restaurante. Permite registrar productos, bebidas y clientes, así como consultar los registros almacenados. Se desarrolla bajo el paradigma de programación orientada a objetos, aplicando principios de diseño para garantizar un código ordenado, funcional y fácil de mantener.

## Estructura del Proyecto
  
restaurante_app/
├── modelos/
│   ├── _init_.py
│   ├── producto.py
│   ├── bebida.py
│   └── cliente.py
├── servicios/
│   ├── _init_.py
│   └── restaurante.py
├── main.py
└── README.md

## Responsabilidad de cada Clase
 
- Producto: Clase base que define los atributos y comportamientos comunes a todos los artículos que se comercializan en el restaurante.
- Bebida: Clase que extiende a Producto, agregando características específicas de las bebidas.
- Cliente: Clase que almacena los datos de identificación y contacto de las personas que visitan el restaurante.
- Restaurante: Clase que gestiona la lógica de negocio: almacenamiento, validación de duplicados y listado de registros.
 
## Relación entre Producto y Bebida
 
Existe una relación de herencia: Bebida hereda directamente de Producto. Esto significa que una bebida es un tipo de producto, por lo que adquiere todos sus atributos y métodos, y puede agregar o modificar los que sean necesarios para su funcionamiento particular.
 
## Principios de Diseño Aplicados
 
### Principio de Responsabilidad Única (SRP)
 
Cada clase cumple una única función y tiene una sola razón para ser modificada. Las clases de modelo solo definen sus propios datos, la clase de servicio gestiona la lógica de negocio, y el archivo principal se encarga de la interacción con el usuario.
 
### Principio de Abierto/Cerrado (OCP)
 
El sistema está abierto para recibir nuevas funcionalidades, pero cerrado para modificar el código existente. Se pueden agregar nuevas categorías de productos sin alterar la lógica de registro o listado ya implementada.
 
### Principio de Sustitución de Liskov (LSP)
 
Las instancias de clases derivadas pueden sustituir sin problemas a las de la clase base. Un objeto de tipo Bebida se puede utilizar en cualquier lugar donde se espere un objeto de tipo Producto, sin generar errores ni comportamientos inesperados.
 
## Instrucciones de Ejecución
 
- 1. Abra la carpeta  restaurante_app  en su editor de código y seleccione el archivo  main.py .
- 2. Presione el botón de reproducción que aparece en la parte superior derecha de la pantalla; automáticamente se abrirá la terminal y se iniciará el programa.
- 3. Al cargar, se mostrará el menú principal:
  
==============================================
            SISTEMA DE RESTAURANTE
==============================================
1. Registrar producto
2. Registrar bebida
3. Registrar cliente
----------------------------------------------
4. Listar productos
5. Listar clientes
----------------------------------------------
6. Salir
Seleccione una opcion:
 
4. Escriba el número de la opción que desea utilizar y presione la tecla Enter:
- Opción 1: Ingrese código, nombre, categoría y precio para guardar un nuevo producto.
- Opción 2: Ingrese los datos generales más el tamaño y tipo de envase para registrar una bebida.
- Opción 3: Ingrese identificación, nombre completo y correo electrónico para registrar un cliente.
- Opción 4: Muestra todos los productos y bebidas que han sido registrados.
- Opción 5: Muestra todos los clientes guardados en el sistema.
- Opción 6: Cierra la aplicación y finaliza su ejecución.
5. Si ingresa datos con formato incorrecto o intenta registrar un código o identificación ya existente, el sistema mostrará un mensaje de aviso y regresará al menú principal para que intente nuevamente.
 
## Reflexión
 
Diseñar proyectos siguiendo buenos principios de diseño es fundamental para garantizar su calidad y durabilidad. Un código bien estructurado reduce la probabilidad de errores, facilita la corrección de fallos y permite agregar nuevas características sin reescribir gran parte del trabajo ya realizado. Además, hace que el proyecto sea comprensible para otras personas y asegura que se pueda mantener y ampliar a lo largo del tiempo sin complicaciones innecesarias.