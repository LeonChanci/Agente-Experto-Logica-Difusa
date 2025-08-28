# 🍳 Chef Virtual + 💧 Sistema de Riego Inteligente

## 📄 Ficha Técnica Académica

| Campo | Información |
|-------|-------------|
| **Universidad** | Politénico Colombiano Jaime Isaza Cadavid 🏫 |
| **Facultad** | Facultad de Ingeniería 📚 |
| **Programa Académico** | Ingeniería Informática 🎓 |
| **Asignatura** | Inteligencia Artificial 🤖 |
| **Docente** | Jorge Eliecer Giraldo Plaza 🧑 |
| **Estudiante** | León Ángel Chancí Guzmán 👨‍🎓 |
| **Año** | 2025 |

## 🚀 Descripción

Sistema web dual que combina:
- **🍳 Sistema Experto Chef Virtual 👨‍🍳**: Recomienda recetas culinarias basándose en los ingredientes disponibles
- **💧 Sistema de Riego con Lógica Difusa 🌿**: Calcula el tiempo óptimo de riego de plantas basado en humedad y temperatura

## 📦 Instalación

**1. Clonar el repositorio:**
```bash
git clone https://github.com/LeonChanci/Agente-Experto-Logica-Difusa
cd Agente-Experto-Logica-Difusa
```

**2. Crear entorno virtual:**
```bash
python -m venv venv
```

**3. Activar entorno virtual:**
```bash
Windows: .\venv\Scripts\activate
Linux/Mac: source venv/bin/activate
```

**4. Instalar dependencias:**
```bash
pip install -r requirements.txt
```

**5. Ejecutar la aplicación:**
```bash
python app.py
```

**6. Abrir en el navegador:**

**http://localhost:5000**

## 🍳 Sistema Experto Chef Virtual 👨‍🍳

**🎯 Funcionalidades**
- Recomendación inteligente de recetas basada en ingredientes disponibles
- Motor de reglas con CLIPS (Sistema experto)
- Puntuación automática de recetas según combinación de ingredientes
- Interfaz web intuitiva para selección de ingredientes

**📋 Ingredientes Disponibles**
- Proteínas: pollo, carne, huevos
- Carbohidratos: pasta, arroz, papas
- Verduras: tomate, cebolla, lechuga

**🧠 Reglas de Inferencia**
- El sistema utiliza 12 reglas expertas como:
- SI tiene pollo Y papas ENTONCES Pollo a la plancha con papas (puntaje 80)
- SI tiene tomate Y cebolla Y lechuga ENTONCES Ensalada (puntaje 90)
- SI tiene huevos SIN cebolla ENTONCES Huevos revueltos (puntaje 65)

## 💧 Sistema de Riego con Lógica Difusa
**🎯 Funcionalidades**
- Cálculo automático del tiempo de riego óptimo
- Sistema difuso con 5 reglas fuzzy
- Visualización gráfica de las funciones de membresía
- Interfaz con sliders interactivos

**📊 Variables del Sistema**

**Entradas:**
- Humedad del suelo (0-100%)
- 🌡️ Temperatura ambiente (0-40°C)

**Salida:** 
- 💧 Tiempo de riego (0-30 minutos)

**🧠 Reglas Difusas**
- SI humedad seca Y temperatura alta ENTONCES riego largo
- SI humedad seca Y temperatura ideal ENTONCES riego medio
- SI humedad seca Y temperatura baja ENTONCES riego medio
- SI humedad óptima ENTONCES riego corto
- SI humedad excesiva ENTONCES riego corto

## 🚀 Tecnologías

**Backend**
- **Flask** - Framework web
- **Python** 🐍 - Lenguaje principal
- **CLIPS** - Motor de sistema experto
- **scikit-fuzzy** - Lógica difusa
- **Matplotlib** - Visualización gráfica

**Frontend**
- **HTML5** - Estructura web
- **CSS3** - Estilos y diseño responsive
- **JavaScript** - Interactividad

## 📁 Estructura del Proyecto

```
Agente-Experto-Logica-Difusa/
├── app.py                 # Aplicación principal Flask
├── chef_virtual.py        # Sistema experto culinario
├── riego_plantas.py       # Sistema difuso de riego
├── requirements.txt       # Dependencias Python
├── static/               # Archivos estáticos (CSS)
│   ├── styles.css
│   ├── styles_logica_difusa.css
│   └── styles_ranges.css
├── templates/            # Plantillas HTML
│   ├── index.html        # Sistema experto
│   └── logica_difusa.html # Sistema difuso
└── README.md            # Este archivo
```

## 🚀 Uso del Sistema
**1. Sistema Experto Chef Virtual** 🥘
- Seleccionar ingredientes disponibles
- El sistema recomienda recetas automáticamente
- Ver puntuación y lógica de decisión

**2. Sistema de Riego Difuso** 🚰
- Ajustar humedad (0-100%)
- Ajustar temperatura (0-40°C)
- Ver tiempo de riego recomendado
- Visualizar activación de reglas fuzzy
- Visualizar gráficos

## 👨‍💻 Autor
León Ángel Chancí Guzmán