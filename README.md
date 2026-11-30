# README - Creación de incidencias con PySide6

## Creación de la pantalla de nueva incidencia

Para realizar esta parte del proyecto hemos trabajado con **Qt Designer** y Python, modificando el diseño de la ventana y conectando los diferentes componentes para poder crear nuevas incidencias.

### 1. Crear la ventana

Hemos trabajado sobre la ventana principal, modificando su distribución y estableciendo el título **Gestor de incidencias**.

También hemos ajustado el tamaño de la ventana y organizado los elementos para que quedaran bien colocados.

### 2. Crear los botones superiores

En la parte superior hemos añadido tres botones (`QPushButton`):

- Incidencias
- Crear nueva incidencia
- Filtrar incidencias

Los hemos colocado uno al lado del otro y hemos cambiado su apariencia utilizando tonos azules, texto blanco y bordes redondeados.

También hemos conectado el botón **Crear nueva incidencia** para mostrar el formulario. Los otros dos botones aparecen en la interfaz, pero todavía no tienen sus acciones activadas.

### 3. Crear el formulario de incidencias

Hemos añadido los campos necesarios para introducir los datos de una incidencia:

- **Nombre:** `QLineEdit` para escribir el nombre.
- **Motivo:** `QTextEdit` para explicar el problema.
- **Estado:** `QComboBox` con las opciones `oberta`, `en_proces`, `bloquejada` y `tancada`.
- **Prioridad:** `QComboBox` con las opciones `baixa`, `mitjana`, `alta` y `critica`.
- **Fecha:** `QDateEdit` para seleccionar el día desde un calendario.
- **Categoría:** `QLineEdit` para indicar la categoría.
- **Responsable:** `QLineEdit` para indicar quién se encarga de la incidencia.

Las listas desplegables las hemos configurado desde Python. Primero limpiamos las opciones y después añadimos los diferentes valores mediante un bucle, utilizando `Status` y `Priority`.

Para la fecha hemos utilizado `QDateEdit`, que permite seleccionar el día desde el calendario.

### 4. Añadir el botón para crear incidencias

En la parte inferior del formulario hemos añadido un botón (`QPushButton`) con el texto **Crear incidencia**.

Lo hemos conectado con el método `create_incident()` de `main_window.py`, que recoge los datos introducidos en los campos y los envía a `IncidentService` para crear la incidencia.

También hemos añadido mensajes para indicar si la incidencia se ha creado correctamente o si se ha producido algún error.

Cuando se crea correctamente, limpiamos los campos del formulario y actualizamos la información.

### 5. Dar estilo a la interfaz

Hemos modificado los colores y la apariencia de los componentes para darle nuestro propio estilo a la ventana.

Hemos utilizado principalmente el azul para los botones y las etiquetas, combinado con el blanco para el fondo y los campos del formulario.

También hemos ajustado los bordes, los tamaños y los espacios entre los elementos para que todo quedara más ordenado.

### 6. Guardar el archivo .ui

Una vez realizados los cambios en Qt Designer, hemos guardado el diseño en el archivo `prova.ui`.

Después hemos generado el archivo Python `ui_kev_mainwindow.py` a partir del diseño, para poder utilizarlo desde nuestra aplicación.

### 7. Conectar la interfaz con Python

En el archivo `main_window.py` hemos realizado los cambios necesarios para conectar los componentes de la interfaz con sus acciones.

También hemos preparado la carga de las opciones de estado y prioridad desde Python, utilizando los valores definidos en `Status` y `Priority`.

Para crear las incidencias utilizamos `IncidentService`, que se encarga de gestionar los datos introducidos en el formulario.

### 8. Problemas encontrados

Al principio tuvimos un problema al ejecutar `main_window.py`, porque intentaba cargar una interfaz desde una ruta que no existía.

Para solucionarlo, añadimos el archivo `ui_kev_mainwindow.py` y ajustamos su utilización para que pudiera cargar correctamente el diseño.

Otro problema fue organizar los archivos que nos había proporcionado el profesor. Nos costó saber qué archivos teníamos que utilizar y cómo estaban relacionados, por lo que tuvimos que revisar las rutas y la estructura del proyecto hasta conseguir que funcionara correctamente.

### 9. Archivos utilizados

Los principales archivos con los que hemos trabajado son:

- `prova.ui`: contiene el diseño de la ventana realizado desde Qt Designer.
- `ui_kev_mainwindow.py`: archivo Python generado a partir del diseño.
- `main_window.py`: contiene las conexiones de los botones y las acciones del formulario.
- `models.py`: contiene los estados y las prioridades de las incidencias.
- `services.py`: contiene las operaciones para gestionar las incidencias.

## Resultado

Al terminar tenemos preparada la pantalla para crear nuevas incidencias, con todos sus campos, las listas desplegables y el selector de fecha.

También hemos conectado el formulario con Python para recoger los datos y crear las incidencias.

Los botones de consultar y filtrar todavía quedan pendientes de conectar.
