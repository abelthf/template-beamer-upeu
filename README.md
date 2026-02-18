# Plantilla Slides 2026 - UPeU - No oficial

Plantilla de presentaciones en LaTeX Beamer para sesiones académicas de la UPeU.

## 📋 Descripción

Esta plantilla proporciona un framework completo para crear presentaciones académicas profesionales utilizando LaTeX Beamer con un estilo personalizado de la UPeU. Incluye múltiples tipos de diapositivas predefinidas para diferentes secciones de una sesión de clase.

## 🎨 Características

- **Diseño personalizado UPeU**: Estilos, colores y tipografías institucionales
- **Múltiples tipos de diapositivas**:
  - Portada
  - Secciones temáticas
  - Sílabo del curso
  - Índice
  - Meditación - IFE
  - Propósito de sesión
  - Motivación
  - Contenido explicativo
  - Actividades prácticas
  - Actividades autónomas
  - Cierre
  - Referencias bibliográficas
  - Página de agradecimiento

- **Gestión de bibliografía**: Integración con BibLaTeX
- **Scripts de utilidad**: Herramientas Python para extraer contenido de PDFs

## �️ Galería de Ejemplos

A continuación se muestran algunas diapositivas de ejemplo de la plantilla:

### Portada
![Slide 1 - Portada](docs/screenshots/slide-01.png)

### Tabla de Contenido
![Slide 13 - Tabla](docs/screenshots/slide-13.png)

### Bloques de Información
![Slide 16 - Bloques](docs/screenshots/slide-16.png)

### Gráficos y Visualizaciones
![Slide 19 - Gráfico](docs/screenshots/slide-19.png)

## �📦 Requisitos

### LaTeX
- **Motor recomendado**: LuaLaTeX (o XeLaTeX)
- **Paquetes requeridos**:
  - beamer
  - fontspec (para LuaLaTeX/XeLaTeX)
  - babel o polyglossia (para español)
  - biblatex con backend biber
  - hyperref
  - ragged2e

### Para compilación con Makefile
- `make`
- `lualatex`
- `biber`

### Para scripts Python (opcional)
- Python 3.7+
- PyMuPDF (fitz): `pip install PyMuPDF`

## 🚀 Instalación

### 1. Clonar o descargar el proyecto

```bash
git clone <url-del-repositorio>
cd template-slides-2026
```

### 2. Instalar dependencias LaTeX

#### En macOS (con MacTeX):
```bash
# Si no tienes MacTeX instalado:
brew install --cask mactex
```

#### En Ubuntu/Debian:
```bash
sudo apt-get install texlive-full
sudo apt-get install biber
```

#### En Windows:
Instalar [MiKTeX](https://miktex.org/) o [TeX Live](https://www.tug.org/texlive/)

### 3. Configurar entorno Python (opcional, para scripts)

```bash
python3 -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install PyMuPDF
```

## 📝 Uso Básico

### Compilar la presentación

#### Opción 1: Usando Makefile (recomendado)

```bash
# Compilar la presentación (incluye optimización automática)
make

# Forzar recompilación completa (con optimización)
make rebuild

# Compilar sin optimización (más rápido para pruebas)
make pdf-no-optimize

# Optimizar PDF existente
make optimize

# Limpiar archivos temporales
make clean
```

**Nota sobre optimización**: Por defecto, `make` optimiza automáticamente el PDF usando Ghostscript, reduciendo el tamaño en ~90% (de ~1.6MB a ~150KB). Para compilar sin optimización (más rápido durante desarrollo), usa `make pdf-no-optimize`.

**Requisito**: Ghostscript debe estar instalado:
```bash
# macOS
brew install ghostscript

# Ubuntu/Debian
sudo apt-get install ghostscript
```

#### Opción 2: Compilación manual

```bash
lualatex main.tex
biber main
lualatex main.tex
lualatex main.tex
```

#### Opción 3: Con pdflatex (alternativa)

```bash
pdflatex main.tex
biber main
pdflatex main.tex
pdflatex main.tex
```

## ✏️ Personalizar la Presentación

### 1. Información básica

Edita las siguientes líneas en `main.tex`:

```latex
\title{Plantilla Slides 2026}
\author{Nombre del Docente}
\date{Fecha}
```

### 2. Portada

```latex
\UPEUCoverFrame{EP. INGENERÍA DE SISTEMAS}{NOMBRE DE LA SESIÓN}{SESIÓN 01}{NOMBRE DEL DOCENTE}
```

### 3. Añadir secciones

```latex
% Sección con imagen
\UPEUSectionFrame[images/imagen.png]{TÍTULO DE LA SECCIÓN}

% Sección sin imagen
\UPEUSectionFrame{TÍTULO DE LA SECCIÓN}
```

### 4. Tipos de diapositivas disponibles

```latex
% Sílabo
\UPEUSilaboFrame{Sílabo del curso}{Contenido del sílabo...}

% Índice de temas
\UPEUIndexFrame{Tema 1}{Tema 2}{Tema 3}{Tema 4}{Tema 5}

% Meditación IFE
\UPEUMeditacionFrame{TÍTULO}{Introducción}{Opciones}{Versículo}{Matutina}{Video}{Tiempo}{Nota}

% Tema con imagen a la derecha
\UPEUTopicWithRightImageFrame{Título del tema}{Contenido...}{ruta/imagen.jpg}

% Instrucciones
\UPEUInstructionFrame{TÍTULO}{Contenido de instrucciones...}

% Actividad práctica
\UPEUActivityFrame{TÍTULO}{Instrucciones de la actividad...}

% Actividad autónoma
\UPEUAutonomousFrame{TÍTULO}{Descripción de la actividad...}

% Contenido con imagen izquierda
\UPEUTitledContentFrame[imagen.jpg]{TÍTULO}{Contenido...}

% Referencias bibliográficas
\UPEUReferencesFrame{\printbibliography[heading=none]}

% Página de agradecimiento
\UPEUThanksFrame
```

## 🎨 Guía de Estilo

### Tipografía
- **Títulos**: Montserrat, tamaño 36, azul noche (#003567)
- **Subtítulos**: Avenir Next LT Pro, tamaño 20, amarillo dorado (#FEC000)
- **Contenido**: Avenir Next LT Pro, tamaño 18, negro

### Colores institucionales

| Color | Código Hex | Comando LaTeX |
|-------|------------|---------------|
| Dorado A | #FACF70 | `\color{UPEUGoldA}` |
| Dorado B | #FEC000 | `\color{UPEUGoldB}` |
| Azul Claro | #00A2E4 | `\color{UPEULightBlue}` |
| Azul Noche | #003567 | `\color{UPEUNightBlue}` |

### Bullets personalizados

```latex
% Bullet gris
\UPEUGreyBullet{Texto del punto}

% Para crear listas completas
\begin{itemize}
  \item Punto 1
  \item Punto 2
  \item Punto 3
\end{itemize}
```

### Referencias de imágenes

Todas las imágenes deben incluir su fuente:
```latex
\textit{Imagen extraída de: Fuente}
```
(Texto tamaño 12, cursiva)

## 📚 Gestión de Bibliografía

### 1. Añadir referencias en `referencias.bib`

```bibtex
@book{knuth1984texbook,
  author = {Donald E. Knuth},
  title = {The TeXbook},
  year = {1984},
  publisher = {Addison-Wesley}
}
```

### 2. Citar en el documento

```latex
% Cita numérica
Según Knuth \cite{knuth1984texbook}...

% Mostrar todas las referencias
\nocite{*}
```

## �️ Optimización del PDF

El Makefile incluye optimización automática del PDF para reducir significativamente el tamaño del archivo.

### Optimización Automática

Por defecto, al ejecutar `make` o `make rebuild`, el PDF se optimiza automáticamente:

```bash
# Compilación con optimización automática (recomendado)
make
```

**Resultado típico**: Reducción de ~1.6 MB a ~150 KB (~90% de reducción)

### Comandos Disponibles

```bash
# Compilar y optimizar automáticamente (por defecto)
make

# Compilar sin optimización (más rápido para desarrollo)
make pdf-no-optimize

# Recompilar desde cero con optimización
make rebuild

# Recompilar sin optimización
make rebuild-no-optimize

# Optimizar un PDF ya existente
make optimize
```

### Configuración de la Optimización

La optimización usa Ghostscript con los siguientes parámetros:
- **Nivel de compatibilidad**: PDF 1.5
- **Configuración**: `/screen` (optimizado para visualización en pantalla)
- **Compresión de fuentes**: Activada con subset de fuentes
- **Compresión de páginas**: Activada
- **Detección de imágenes duplicadas**: Activada

### Instalación de Ghostscript

Si Ghostscript no está instalado:

```bash
# macOS
brew install ghostscript

# Ubuntu/Debian
sudo apt-get install ghostscript

# Verificar instalación
gs --version
```

**Nota**: Si Ghostscript no está instalado, el Makefile compilará normalmente pero mostrará una advertencia y no optimizará el PDF.

## �🔧 Scripts de Utilidad

El proyecto incluye varios scripts Python para trabajar con PDFs:

### extract_template.py
Extrae texto e imágenes del PDF original de la plantilla.

```bash
python scripts/extract_template.py
```

### extract_images_keypages.py
Extrae imágenes de páginas clave específicas.

```bash
python scripts/extract_images_keypages.py
```

### extract_bullets.py
Analiza y extrae elementos de diseño (bullets, rectángulos).

```bash
python scripts/extract_bullets.py
```

### Otros scripts disponibles:
- `extract_layout.py`: Analiza el diseño de las páginas
- `extract_left_bar.py`: Extrae elementos de la barra lateral
- `compare_pages.py`: Compara diseños entre páginas

## 📁 Estructura del Proyecto

```
template-slides-2026/
├── main.tex                    # Documento principal (incluye las secciones)
├── seccion01_presentacion.tex  # Presentación y Sílabo
├── seccion02_indice.tex        # Índice de contenidos
├── seccion03_meditacion.tex    # Meditación - IFE
├── seccion04_proposito.tex     # Propósito de Sesión
├── seccion05_motivacion.tex    # Motivación
├── seccion06_explica.tex       # Explica (contenido principal)
├── seccion07_aplica.tex        # Aplica (actividades prácticas)
├── seccion08_crea.tex          # Crea (actividades autónomas)
├── seccion09_cierre.tex        # Cierre
├── seccion10_referencias.tex   # Referencias bibliográficas
├── seccion11_gracias.tex       # Página de agradecimiento
├── upeu-beamer.sty            # Estilo personalizado UPEU
├── referencias.bib            # Bibliografía
├── Makefile                   # Script de compilación con optimización
├── README.md                  # Este archivo
├── images/                    # Imágenes de la presentación
│   ├── logonuevoupeu-blue.pdf
│   ├── fondo_upeu.png
│   ├── meditacion_ife.png
│   ├── proposito_sesion.png
│   ├── motivacion.png
│   ├── explica.png
│   ├── aplica.png
│   ├── crea.png
│   └── cierre.png
├── assets/
│   └── extracted/             # Imágenes extraídas de PDFs
├── scripts/                   # Scripts Python de utilidad
│   ├── extract_template.py
│   ├── extract_images_keypages.py
│   ├── extract_bullets.py
│   ├── extract_layout.py
│   ├── extract_left_bar.py
│   └── compare_pages.py
└── comparisons/               # Resultados de comparaciones
```

## 🎯 Estructura Recomendada de una Sesión

1. **Portada**: Información del curso y sesión
2. **Sílabo**: Presentación del sílabo del curso
3. **Índice**: Temas a tratar en la sesión
4. **Meditación - IFE**: Reflexión espiritual (5-7 minutos)
5. **Propósito de Sesión**: Objetivo de aprendizaje (Verbo + Objeto + Condición)
6. **Motivación**: Actividades introductorias
7. **Explica**: Desarrollo del contenido (20-30 diapositivas máx.)
8. **Aplica**: Actividad práctica
9. **Crea**: Actividad autónoma
10. **Cierre**: Resumen y reflexión
11. **Referencias**: Bibliografía utilizada
12. **Agradecimiento**: Página final

## 🐛 Solución de Problemas

### Error: "Font not found"
- Asegúrate de usar LuaLaTeX o XeLaTeX
- Verifica que las fuentes Montserrat y Avenir estén instaladas en tu sistema

### Error de compilación de bibliografía
```bash
# Limpiar archivos auxiliares y recompilar
make clean
make rebuild
```

### Las imágenes no aparecen
- Verifica la ruta relativa de las imágenes
- Asegúrate de que las imágenes existan en las carpetas `images/` o `assets/extracted/`

### Timeout de compilación
- Reduce el número de imágenes de alta resolución
- Optimiza las imágenes antes de incluirlas

### El PDF es muy grande (más de 1 MB)
```bash
# Ejecutar manualmente la optimización
make optimize

# O recompilar con optimización automática
make rebuild
```

### Error: "Ghostscript not found"
Si ves advertencias sobre Ghostscript:
```bash
# macOS
brew install ghostscript

# Ubuntu/Debian
sudo apt-get install ghostscript

# Verificar instalación
gs --version
```
**Nota**: La compilación funcionará sin Ghostscript, pero el PDF no se optimizará automáticamente.

### Optimización muy lenta
Para desarrollo rápido, usa la compilación sin optimización:
```bash
make pdf-no-optimize
```
Usa `make optimize` solo al final cuando necesites el PDF final optimizado.

## 📖 Recursos Adicionales

- [Documentación de Beamer](https://ctan.org/pkg/beamer)
- [BibLaTeX Manual](https://ctan.org/pkg/biblatex)
- [LuaLaTeX Guide](http://www.luatex.org/)

## 🤝 Contribuciones

Para contribuir al desarrollo de esta plantilla:

1. Crea un fork del proyecto
2. Crea una rama para tu feature (`git checkout -b feature/nueva-caracteristica`)
3. Commit tus cambios (`git commit -am 'Añadir nueva característica'`)
4. Push a la rama (`git push origin feature/nueva-caracteristica`)
5. Crea un Pull Request

## 📄 Licencia

Este proyecto es propiedad de la Universidad Peruana Unión del Este (UPEU) y está destinado para uso académico interno.

## 📧 Contacto

Para preguntas o soporte sobre esta plantilla, contacta al equipo de tecnología educativa de la UPEU.

---

**Última actualización**: Febrero 2026
