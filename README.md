# Gestor de Gastos e Ingresos (CLI)

Aplicación sencilla de consola hecha en Python para registrar ingresos y gastos personales, calcular el balance total y guardar el historial automáticamente en un archivo JSON.

> **Nota:** Este proyecto fue escrito **100% a mano desde cero** como ejercicio práctico para retomar Python y reforzar fundamentos de programación antes de avanzar hacia proyectos de datos e IA.

## Funcionalidades

- Registrar ingresos (`income`) y gastos (`expense`) con monto y justificación. (i/e)
- Validar entradas numéricas para evitar cierres inesperados (`try/except`).
- Ver todos los registros numerados junto con el total de ingresos, total de gastos y balance. (v)
- Eliminar registros por número. (d)
- Persistencia automática en `data.json`.

## Conceptos practicados

- Listas y diccionarios en Python
- Bucles (`while`, `for`, `enumerate`) y condicionales (`if/elif/else`)
- Funciones, parámetros, `return` y alcance de variables
- Manejo de errores (`try/except`)
- Lectura y escritura de archivos con `with` y el módulo `json`
- Control de versiones con Git y gestión de proyectos con `uv`

## Cómo ejecutarlo

Requisitos: Python 3.12+ (o `uv`).

```bash
# Con uv
uv run main.py

# O directamente con Python
python3 main.py
```

## Opciones del menú

| Tecla | Acción |
| :---: | :--- |
| `i` | Agregar un ingreso |
| `e` | Agregar un gasto |
| `v` | Ver registros y balance total |
| `d` | Eliminar un registro |
| `q` | Guardar y salir |
