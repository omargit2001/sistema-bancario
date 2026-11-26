# Sistema Bancario

Proyecto educativo de consola para practicar estructuras de datos, operaciones bancarias básicas, autenticación y registro de acciones en archivos, sin utilizar una base de datos.

## Funcionalidades

- Registrar y buscar clientes por CI.
- Depositar y retirar dinero después de verificar la contraseña.
- Mostrar clientes y saldos de la sesión actual.
- Solicitar turnos con prioridades normal, preferente o urgente.
- Atender turnos por prioridad, respetando FIFO en empates y aplicando envejecimiento.
- Consultar el flujo de una operación mediante un grafo dirigido.
- Consultar el historial de acciones guardado en un archivo.

## Estructuras de datos

- **Diccionario (`dict`)**: almacena los clientes usando su CI como clave. La búsqueda tiene un costo promedio de $O(1)$.
- **Pila (`Pila`)**: mantiene las acciones recientes en orden LIFO (última en entrar, primera en salir). Incluye `push`, `pop`, `peek`, `esta_vacia` y `len`.
- **Cola (`Cola`)**: administra los turnos en orden FIFO (primero en entrar, primero en salir), usando `collections.deque`.
- **Heap binario (`HeapTurnos`)**: implementado desde cero sobre una lista, sin `heapq`; organiza los turnos por prioridad (normal, preferente o urgente) y conserva el orden de llegada cuando empatan. Incluye inserción y extracción del máximo con flotación y hundimiento. Para que las prioridades altas no acaparen el servicio, después de tres atenciones prioritarias consecutivas se atiende el turno pendiente de menor prioridad y más antiguo.
- **Grafo dirigido (`GrafoDirigido`)**: representa el flujo de una operación bancaria y permite obtener la ruta mínima entre sus etapas.

### Alcance de la versión v2

La familia seleccionada para el flujo nuevo es **heap** (una sola familia, como pide la consigna). El flujo es solicitar un turno con prioridad y atender el siguiente según prioridad y orden de llegada. Además, aplica **envejecimiento dinámico (aging)**: cada 60 segundos de espera, el turno gana un nivel de prioridad efectiva, hasta un máximo de urgente. Así, una solicitud normal que espere dos minutos puede empatar con los turnos urgentes; los empates conservan FIFO. La prioridad efectiva se actualiza al consultar o atender turnos. Para mantener la propiedad del heap, cada actualización reconstruye el orden de la lista; consultar o atender cuesta O(n), mientras que insertar cuesta O(log n). La regla adicional de equidad también atiende un turno de menor prioridad después de tres atenciones prioritarias consecutivas si todavía lo hay. Las prioridades originales son 0 (normal), 1 (preferente) y 2 (urgente); el sistema educativo no verifica por sí mismo la justificación de esas categorías.

No se agregan árbol binario ni BST en esta versión para respetar el requisito de elegir una sola familia. El diccionario existente sigue siendo el índice de clientes por CI.

### Alcance de la versión v3

V3 mantiene intacto el funcionamiento de v2 y agrega una segunda estructura independiente: un grafo dirigido para representar el flujo de una operación bancaria. Esto no reemplaza el heap; ambos se usan en funciones distintas.

## ¿Por qué usamos un grafo en v3?

Se usa un grafo porque una operación bancaria no es una lista ni una jerarquía: tiene etapas con relaciones dirigidas y puede ampliarse con caminos alternativos. El grafo permite verificar que existe una ruta desde `SOLICITUD` hasta `FINALIZACION` y añadir estados futuros sin cambiar el resto del sistema.

La aplicación utiliza la ruta corta por amplitud (BFS) al solicitar turnos y en la opción 9 del menú. Esta búsqueda evita recorrer una única rama fija y permite encontrar el camino mínimo por cantidad de etapas.

## Caso límite

Si se consulta una ruta entre etapas desconectadas o que no existen, el método `ruta_mas_corta` devuelve `None`; el menú informa que no existe una ruta. Las pruebas incluyen este caso para evitar recorridos infinitos o respuestas falsas.

## Estructura del proyecto

```text
.
├── main.py                  # Lanzador de la aplicación
├── README.md
├── historial_banco.jsonl    # Se crea al registrar la primera acción
├── src/
│   ├── main.py              # Entrada de la aplicación
│   ├── menu.py              # Menú de consola
│   ├── banco.py             # Operaciones y coordinación de estructuras
│   ├── cliente.py           # Cliente y autenticación
│   ├── pila.py              # Historial LIFO en memoria
│   ├── cola.py              # Turnos FIFO
│   ├── heap_turnos.py       # Turnos por prioridad mediante max-heap binario
│   ├── grafo.py             # Grafo dirigido y ruta mínima BFS
│   ├── seguridad.py         # Hashes de contraseñas
│   └── registro.py          # Lectura y escritura JSONL
└── tests/
    ├── test_sistema_bancario.py
    └── test_heap_turnos.py
```

## Requisitos

Python 3.10 o posterior. El proyecto usa únicamente la biblioteca estándar de Python, por lo que no hace falta instalar paquetes adicionales.

## Ejecutar

Desde la carpeta raíz del proyecto, inicia el programa con:

```sh
python3 main.py
```

En el menú puedes registrar clientes, hacer operaciones con su CI y contraseña, pedir turnos y consultar el historial guardado. La contraseña se solicita con `getpass`, así que no se muestra mientras se escribe.

## Historial en archivo

El banco agrega las acciones exitosas a `historial_banco.jsonl`, ubicado en la raíz del proyecto. El archivo se crea automáticamente al realizar la primera acción registrada. Cada línea contiene un objeto JSON independiente con campos como fecha, tipo de acción, CI, detalle, monto y saldo resultante. Por ejemplo:

```json
{"fecha":"2026-10-07T12:00:00+00:00","accion":"deposito","ci":"111","detalle":"Depósito de Bs. 50.00 para Carlos Silva","monto_bs":50.0,"saldo_bs":150.0}
```

La opción 6 del menú muestra los eventos que están en el archivo. Las contraseñas no se incluyen en el JSONL. Los valores monetarios del ejemplo son ilustrativos.

## Ejecutar las pruebas

```sh
python3 -m unittest discover -s tests -v
```

Las pruebas comprueban, entre otras cosas, operaciones bancarias, orden LIFO/FIFO, prioridad, envejecimiento y equidad del heap, autenticación y persistencia del historial. Usan un reloj controlado para verificar el aging y archivos temporales, por lo que no deberían crear un historial de prueba en la carpeta del proyecto.

### Entrega de la actividad

1. **Dominio:** sistema bancario.
2. **Repositorio y branch:** rama v3 creada desde v2.
3. **Grafo agregado:** grafo dirigido que representa las etapas `SOLICITUD -> VALIDACION -> OPERACION -> REGISTRO -> FINALIZACION`.
4. **Flujo donde se usa:** al solicitar un turno se obtiene y se muestra la ruta mínima del flujo; también existe una opción independiente en el menú.
5. **La uso porque…** el grafo modela relaciones dirigidas entre etapas y permite ampliar el flujo o encontrar caminos alternativos sin convertirlo en una segunda jerarquía.
6. **Caso límite:** consultar etapas desconectadas o inexistentes devuelve `None` y no realiza recorridos inválidos.

La versión v2 se conserva sin sobrescribir su implementación de heap y envejecimiento; v3 agrega el grafo sobre esa base.

## Alcance y seguridad

Este programa es una demostración educativa, no un sistema bancario de producción. Los clientes, sus hashes y saldos viven en memoria y se pierden al cerrar el programa; únicamente el historial de eventos queda guardado en el JSONL. Por tanto, el archivo no permite recuperar el estado actual de las cuentas.

El historial contiene datos personales como CI y nombres y se guarda como texto legible. Protégelo con permisos adecuados y no lo publiques. El hash de contraseña evita guardar la contraseña original, pero no sustituye las medidas de seguridad, almacenamiento duradero, control de acceso, auditoría y gestión de transacciones necesarias en una aplicación real.
