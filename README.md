# 💰 Expense Tracker - Gestor de Gastos Personales

Una aplicación de consola desarrollada en Python para registrar y consultar gastos personales. Permite almacenar la información en un archivo JSON, visualizar los gastos registrados y calcular el total gastado.

## 📷 Vista previa

```text
==== GESTOR DE GASTOS ====
1. Agregar gasto
2. Ver gastos
3. Ver total
4. Salir
Seleccione una opción:
```

---

## 🎬 Demo
![Expense tracker](expense-tracker-demo.gif)

## 🚀 Requisitos

* Python 3.8 o superior.

Verifica tu instalación ejecutando:

```bash
python --version
```

o

```bash
python3 --version
```

---

## 📥 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/guevaraj31/expense-tracker.git
```

### 2. Ingresar al directorio del proyecto

```bash
cd expense-tracker
```

---

## ▶️ Ejecución

Ejecuta el programa con:

```bash
python main.py
```

o, dependiendo de tu sistema:

```bash
python3 main.py
```

---

## 📂 Estructura del proyecto

```text
.
├── main.py
├── expenses.json
├── README.md
└── .gitignore
```

---

## ⚙️ ¿Cómo funciona?

* El usuario puede registrar nuevos gastos indicando una descripción y un valor.
* Los gastos se almacenan de forma persistente en un archivo `expenses.json`.
* Es posible consultar la lista de gastos registrados.
* El programa calcula automáticamente el total de gastos acumulados.
* La información permanece disponible entre ejecuciones del programa.

---

## ✨ Funcionalidades

* ➕ Registrar un nuevo gasto.
* 📋 Consultar todos los gastos registrados.
* 💵 Calcular el total gastado.
* 💾 Persistencia de datos mediante archivos JSON.
* 🛡️ Manejo básico de errores para archivos inexistentes o vacíos.

---

## 🧠 Conceptos utilizados

Este proyecto utiliza conceptos básicos e intermedios de Python:

* Funciones.
* Variables y constantes.
* Condicionales.
* Bucles `while`.
* Listas y diccionarios.
* Manejo de archivos.
* Serialización y deserialización de datos JSON.
* Comprensiones de listas y funciones agregadas (`sum`).
* Uso de módulos estándar:

  * `json`
  * `os`

---

## 🎓 Objetivo

Este proyecto fue creado con fines educativos para practicar:

* Programación estructurada en Python.
* Persistencia de datos mediante archivos.
* Organización del código en funciones reutilizables.
* Manipulación de estructuras de datos.
* Desarrollo de aplicaciones de consola.

---

## 🔮 Posibles mejoras

Algunas funcionalidades que podrían agregarse en futuras versiones:

* Editar gastos existentes.
* Eliminar gastos.
* Registrar categorías (alimentación, transporte, entretenimiento, etc.).
* Filtrar gastos por fecha.
* Generar reportes mensuales.
* Exportar la información a CSV o Excel.

---

## 🤝 Contribuciones

Las sugerencias y mejoras son bienvenidas. Si deseas contribuir:

1. Haz un fork del repositorio.
2. Crea una rama para tu mejora.
3. Realiza los cambios.
4. Envía un Pull Request.

---

## 📄 Licencia

Este proyecto se distribuye bajo la licencia MIT.
