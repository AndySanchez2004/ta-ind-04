# TA-IND-04 — Análisis de Rendimiento Paralelo aplicado al PFC

Informe técnico individual de la Unidad 4 de Aplicaciones Distribuidas (ISR-701).

## Identificación

| Campo | Valor |
|---|---|
| Código de actividad | TA-IND-04 |
| Universidad | Universidad Técnica Estatal de Quevedo |
| Facultad | Ciencias de la Computación |
| Carrera | Ingeniería de Software |
| Asignatura | Aplicaciones Distribuidas (ISR-701) — Unidad 4 |
| Período académico | 2026–2027 PPA |
| Docente responsable | Gleiston C. Guerrero-Ulloa, M.Sc. |
| Estudiante | Sánchez Pilaloa Andy Paúl |
| PFC de referencia | AGLS — TiendaTech |
| **Transformación declarada como foco** | **T2 — Agrupación y agregación** |

## Origen de los datos base

Los datos experimentales proceden de la práctica grupal PE-U4, realizada por el
equipo integrado por Lozano Morales José Alejandro, Sánchez Pilaloa Andy Paúl y
Urbina Romero Isaías Abraham.

| Campo | Valor |
|---|---|
| Repositorio de origen | https://github.com/JoseLozanoMorales/pe-u4-spark-equipo-b |
| Commit | `ec7ef8fbb0c6f23da63fd070bd25b61e4f6e1c49` |
| Plataforma de ejecución | Google Colab |
| Versión de PySpark | 3.5.0 |
| Unidades de procesamiento | 1, 2 y 4 (modo local) |

La copia de los datos empleados en este informe se encuentra en
`datos/tiempos_base.csv`.

### Mediciones adicionales

El escalado con 1, 2 y 4 unidades de la transformación declarada como foco (T2)
no formaba parte de la práctica grupal, que únicamente midió el escalado de T3.
Se ejecutó por tanto una medición adicional sobre el mismo código y el mismo
dataset, respetando el protocolo original: cinco repeticiones, una ejecución de
calentamiento descartada, mediana como estadístico y número de particiones
constante. Esta ampliación se declara en la sección 2 del informe.

## Compilación del documento

El documento principal es `docs/TA_IND_04_Informe.tex`. Requiere una
distribución LaTeX con `biblatex` y `biber` (TeX Live 2023 o superior, MiKTeX o
Overleaf).

Desde el directorio `docs/`, ejecutar **en este orden exacto**:

```bash
cd docs
pdflatex TA_IND_04_Informe.tex
biber    TA_IND_04_Informe
pdflatex TA_IND_04_Informe.tex
pdflatex TA_IND_04_Informe.tex
```

La primera pasada de `pdflatex` genera los archivos auxiliares; `biber` procesa
la bibliografía a partir de `references.bib`; las dos pasadas finales resuelven
las referencias cruzadas y la numeración. El resultado es
`docs/TA_IND_04_Informe.pdf`, incluido en este repositorio.

### Paquetes requeridos

`amsmath`, `booktabs`, `graphicx`, `siunitx`, `biblatex` (estilo `ieee`, backend
`biber`), `hyperref`, `geometry`, `float`.

## Estructura del repositorio

```
ta-ind-04-sanchez/
├── README.md
├── LICENSE
├── docs/
│   ├── TA_IND_04_Informe.tex
│   ├── TA_IND_04_Informe.pdf
│   └── references.bib
├── datos/
│   └── tiempos_base.csv
└── figuras/
    └── fig_speedup.png
```

## Declaración de uso de inteligencia artificial generativa

La declaración completa, con herramienta, propósito y secciones asistidas, se
encuentra en la sección 9 del informe.

## Licencia

MIT. Véase `LICENSE`.
