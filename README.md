# 🏢 SARIIS - Sistema de Reportes de Incidentes y Mantenimiento ITM

**Versión Oficial 2026**

**SARIIS** es una aplicación web moderna y completa para el **Instituto Tecnológico de Minatitlán (TecNM Minatitlán)** que permite a estudiantes, docentes y personal administrativo reportar y gestionar incidentes de mantenimiento en el campus de forma eficiente y centralizada.

## ✨ Características Principales

### 🎯 Para Estudiantes y Docentes
- ✅ **Panel Principal Unificado** - Dashboard compartido con estadísticas personales y acciones rápidas
- ✅ **Crear Reportes** - Formulario intuitivo para reportar incidentes de mantenimiento
- ✅ **Seguimiento de Reportes** - Vista completa de todos los reportes con filtros avanzados por estado
- ✅ **Perfil de Usuario** - Modal estilo Microsoft Teams con información personal completa
- ✅ **Estado En Línea** - Indicador visual de actividad del usuario
- ✅ **Reportes Recientes** - Widget con los últimos 2 reportes en el panel principal
- ✅ **Centro de Ayuda** - Documentación de soporte accesible desde el dashboard
- ✅ **Historial Completo** - Lista detallada de todos los reportes creados

### 👔 Para Administración
- ✅ **Módulo de Dirección** - Analytics avanzados con métricas en tiempo real y KPIs
- ✅ **Gestión de Reportes** - Panel completo para administrar todos los reportes del sistema
- ✅ **Dashboard Jefe de Mantenimiento** - Coordinación y gestión de trabajos de mantenimiento
- ✅ **Agenda Técnica** - Programación de mantenimientos para técnicos
- ✅ **Filtros Avanzados** - Análisis por semestre, mes, año y período académico
- ✅ **Estadísticas Detalladas** - Distribución de estados, áreas más afectadas, edificios con más incidentes

### 🎨 Diseño y Experiencia de Usuario
- 🌓 **Tema Oscuro/Claro** - Soporte completo para ambos temas con persistencia
- 📱 **Diseño Responsive** - Funciona perfectamente en dispositivos móviles, tablets y desktop
- ✨ **Notificaciones Elegantes** - Mensajes de éxito/error con animaciones suaves
- 🎭 **Material Design** - Iconos Material Symbols integrados
- 🔐 **Gestión de Sesiones** - Control de acceso basado en roles con redirecciones seguras

---

## � Roles de Usuario y Funcionalidades

### 1. **Estudiante**
- Acceso al dashboard unificado con estadísticas personales
- Creación de reportes de incidentes
- Seguimiento completo de reportes con filtros por estado
- Visualización de reportes recientes
- Acceso al centro de ayuda
- Perfil con información académica
- Indicador de estado en línea

### 2. **Docente**
- **Funcionalidades idénticas a Estudiante** - Dashboard compartido con perspectiva docente
- Reporte de incidentes desde el punto de vista del personal académico

### 3. **Admin (Administrador)**
- Acceso al hub administrativo central
- **Analytics Completos**:
  - Conteo total de reportes
  - Reportes activos
  - Nuevos reportes del día
  - Reportes resueltos
  - Distribución de estados (gráficos de pastel/barras)
  - Top 4 áreas problemáticas
  - Top 6 edificios afectados
  - Línea de tiempo de últimos 6 incidentes
- **Gestión de Reportes**:
  - Vista de todos los reportes del sistema con información del reportero
  - Actualización de estados (Pendiente → En Proceso → Resuelto)
  - Filtros por usuario, área, edificio y estado
- Filtros por:
  - Año específico
  - Mes específico
  - Semestre (Ene-Jun, Ago-Dic)
  - Periodo de verano

---

## 🏗️ Arquitectura del Sistema

### Backend
- **Framework**: Flask 3.1.3
- **Base de Datos**: SQLite (sariis.db - creada automáticamente)
- **Autenticación**: Sesiones basadas en roles con validación
- **Seguridad**: Clave secreta para sesiones, decoradores de protección de rutas
- **Versión Python**: 3.11+

### Frontend
- **Estilos**: Tailwind CSS 3.4.19 con tema personalizado
- **Iconos**: Google Material Symbols Outlined
- **Tipografía**: Familia de fuentes Lexend
- **JavaScript**: Vanilla ES6+ con controladores basados en clases
- **Plantillas**: Jinja2

### Rutas Principales

| Ruta | Roles | Descripción |
|------|-------|-------------|
| `/` | Todos | Página de inicio de sesión |
| `/panel` | Estudiante, Docente | Dashboard principal |
| `/mis-reportes` | Estudiante, Docente | Vista detallada de reportes |
| `/ayuda` | Autenticados | Centro de ayuda |
| `/admin` | Admin | Hub administrativo |
| `/direccion` | Admin | Analytics e inteligencia |
| `/admin/reportes` | Admin | Gestión de reportes |
| `/jefe-mantenimiento` | Admin, Jefe | Dashboard jefe mantenimiento |
| `/tecnico` | Técnico | Agenda técnica |
| `/logout` | Todos | Cierre de sesión |

---

## 📋 Estructura del Proyecto

```
SARIIS/
├── app.py                          # Aplicación principal Flask
├── db.py                           # Gestión de base de datos SQLite
├── debug_api.py                    # Scripts de depuración API
├── debug_check.js                  # Scripts de verificación
├── debug_mis_reportes.py           # Depuración de reportes
├── extract_mis_reportes_js.py      # Extracción de datos JS
├── package.json                    # Dependencias Node.js
├── requirements.txt                # Dependencias Python
├── tailwind.config.js              # Configuración Tailwind CSS
├── TEST_CREDENTIALS.md             # Credenciales de prueba
├── README.md                       # Este archivo
│
├── backups/                        # Copias de seguridad
├── statics/                        # Archivos estáticos
│   ├── css/
│   │   ├── output.css              # CSS compilado Tailwind
│   │   └── tailwind.css            # CSS base Tailwind
│   └── js/
│       └── login/
│           ├── loginController.js  # Controlador de autenticación
│           ├── main.js             # Código auxiliar
│           └── controllers/
│               └── loginController.js
│
└── templates/                      # Plantillas HTML
    ├── login.html                  # Página de login
    └── docente/                    # Interfaces docente
        └── dashboard.html          # Dashboard docente
    └── paginas/                    # Páginas principales
        ├── admin_home.html         # Home admin
        ├── admin_reportes.html     # Gestión reportes admin
        ├── agenda.html             # Agenda técnica
        ├── analytics.html          # Analytics dirección
        ├── ayuda.html              # Centro de ayuda
        ├── dashboard.html          # Dashboard estudiante/docente
        ├── jefe_dashboard.html     # Dashboard jefe
        └── mis_reportes.html       # Vista reportes usuario
```

---

## 🚀 Instalación y Configuración

### Requisitos Previos
- **Python 3.11+**
- **pip** (gestor de paquetes Python)
- **Node.js** (para Tailwind CSS, opcional)
- **Git** (opcional para control de versiones)

### Instalación Paso a Paso

#### 1. Clonar o Descargar el Proyecto
```bash
git clone <repositorio>
cd SARIIS
```

#### 2. Configurar Entorno Virtual Python
```bash
# Crear entorno virtual
python -m venv .venv

# Activar entorno virtual
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1

# Windows (CMD):
.venv\Scripts\activate.bat

# Linux/Mac:
source .venv/bin/activate
```

#### 3. Instalar Dependencias Python
```bash
pip install -r requirements.txt
```

#### 4. (Opcional) Configurar Tailwind CSS
```bash
npm install
npx tailwindcss -i ./statics/css/tailwind.css -o ./statics/css/output.css --watch
```

#### 5. Ejecutar la Aplicación
```bash
python app.py
```

La aplicación estará disponible en: **http://localhost:5000**

---

## 🔐 Credenciales de Prueba

### Estudiantes
| Número de Control | Contraseña | Nombre | Carrera |
|---|---|---|---|
| 22230726 | 22230726 | ROBERTO DE JESÚS HERNÁNDEZ STOREY | Ingeniería en Sistemas Computacionales |
| 22230719 | 22230719 | YATZIRI JIMENEZ VALDÉS | Ingeniería en Sistemas Computacionales |
| 22230654 | 22230654 | CARLOS RAFAEL MARTINEZ HERNANDEZ | Ingeniería en Sistemas Computacionales |

### Personal Administrativo
| Número de Control | Contraseña | Nombre | Rol |
|---|---|---|---|
| 111111 | pass123 | Carlos Admin | admin |
| 654321 | pass123 | María Docente | docente |
| 222222 | pass123 | Pedro Técnico | tecnico |
| 333333 | pass123 | Juan Jefe | jefe |

---

## 🗺️ Rutas Disponibles

| Ruta | Descripción | Requiere Login | Acceso |
|---|---|---|---|
| `/` | Página de login | No | Todos |
| `/panel` | Panel principal | Sí | Estudiante, Docente |
| `/mis-reportes` | Todos los reportes del usuario | Sí | Estudiante, Docente |
| `/ayuda` | Centro de ayuda | Sí | Autenticados |
| `/admin` | Hub administrativo | Sí | Admin |
| `/direccion` | Analytics y estadísticas | Sí | Admin |
| `/admin/reportes` | Gestión de reportes | Sí | Admin |
| `/jefe-mantenimiento` | Dashboard jefe | Sí | Jefe |
| `/tecnico` | Agenda técnico | Sí | Técnico |
| `/logout` | Cerrar sesión | - | - |

---

## 🔌 APIs REST Disponibles

### Autenticación
**POST `/api/login`**
```json
{
  "numero_control": "22230726",
  "password": "22230726"
}
```
**Respuesta exitosa:**
```json
{
  "success": true,
  "message": "Login exitoso",
  "redirect": "/panel"
}
```

### Reportes de Usuario
**POST `/api/reportes`** - Crear nuevo reporte
```json
{
  "titulo": "Puerta rota en Edificio A",
  "area": "Infraestructura",
  "edificio": "Edificio A",
  "descripcion": "La puerta del salón 205 está rota"
}
```

**GET `/api/reportes`** - Obtener reportes del usuario
```json
{
  "success": true,
  "reportes": [
    {
      "id": 1,
      "titulo": "Puerta rota...",
      "area": "Infraestructura",
      "estado": "Pendiente",
      "fecha_creacion": "2026-03-17 10:30:00"
    }
  ]
}
```

**GET `/api/reportes/recientes/<limit>`** - Obtener N reportes recientes

### APIs Administrativas
**GET `/api/admin/analytics`** - Datos de analytics filtrados
- Parámetros: `year`, `month`, `period` (all|ene_jun|ago_dic|verano)

**GET `/api/admin/reportes`** - Lista de todos los reportes del sistema

**PATCH `/api/admin/reportes/<id>`** - Actualizar estado de reporte
```json
{
  "estado": "En Proceso"
}
```

---

## 💾 Base de Datos

### Conexión
- **Tipo:** SQLite3
- **Archivo:** `sariis.db` (se crea automáticamente)

### Tablas

#### Usuarios (`users`)
| Campo | Tipo | Descripción |
|---|---|---|
| id | INTEGER | ID único (PK) |
| numero_control | TEXT | Número de control (UNIQUE) |
| password | TEXT | Contraseña (almacenada) |
| nombre | TEXT | Nombre completo |
| roles | TEXT | Rol del usuario |
| correo_institucional | TEXT | Email institucional |
| carrera | TEXT | Carrera/programa |
| activo | BOOLEAN | Estado del usuario |
| created_at | TIMESTAMP | Fecha de creación |

#### Reportes (`reportes`)
| Campo | Tipo | Descripción |
|---|---|---|
| id | INTEGER | ID único (PK) |
| user_id | INTEGER | Referencia al usuario (FK) |
| titulo | TEXT | Título del reporte |
| area | TEXT | Área afectada |
| edificio | TEXT | Edificio donde ocurre |
| descripcion | TEXT | Descripción detallada |
| estado | TEXT | Estado: Pendiente, En Proceso, Resuelto |
| fecha_creacion | TIMESTAMP | Fecha de creación |

---

## 🛠️ Tecnologías Utilizadas

### Backend
- **Flask 3.1.3** - Framework web Python
- **SQLite3** - Base de datos relacional ligera
- **Python 3.11+** - Lenguaje de programación

### Frontend
- **HTML5** - Estructura semántica
- **Tailwind CSS 3.4.19** - Framework CSS utility-first
- **JavaScript ES6+** - Interactividad sin frameworks
- **Material Symbols** - Iconografía moderna
- **Jinja2** - Motor de plantillas

### Herramientas de Desarrollo
- **Git** - Control de versiones
- **Node.js** - Gestión de dependencias frontend
- **npm** - Gestor de paquetes JavaScript

---

## 🎯 Funcionalidades Detalladas

### 📱 Dashboard Principal (`/panel`)
- Saludo personalizado al usuario
- Acciones rápidas (Crear reporte, ver historial)
- Últimos 2 reportes creados
- Modal de perfil estilo Microsoft Teams
- Indicador de estado en línea (verde/gris)
- Formulario disponible para crear reportes

### 📊 Mis Reportes (`/mis-reportes`)
- Vista completa de todos los reportes
- Filtros por estado (Pendiente, En Proceso, Resuelto)
- Información detallada por reporte
- Búsqueda y ordenamiento

### 👤 Modal de Perfil
- Foto de perfil con indicador de estado
- Nombre y rol
- Número de control
- Carrera
- Correo institucional
- Fecha de registro
- Cierra con X, click fuera o tecla Escape

### 📢 Sistema de Notificaciones
- Mensajes flotantes en esquina superior derecha
- Colores diferenciados: Verde (éxito), Rojo (error), Azul (info)
- Animación pulse para llamar atención
- Desaparece automáticamente

---

## 🔄 Flujo de Autenticación

1. Usuario accede a `/`
2. Ingresa número de control y contraseña
3. Se valida contra la base de datos
4. Si es correcto:
   - Se guarda en sesión
   - Se redirige según rol
5. Login fallido muestra error rojo

---

## 🔒 Consideraciones de Seguridad

⚠️ **Para Entornos de Producción:**
- Cambiar la `SECRET_KEY` en `app.py` por una clave segura y única
- Implementar hash de contraseñas (bcrypt, argon2, scrypt)
- Configurar HTTPS/SSL
- Agregar validación CSRF en formularios
- Implementar rate limiting en endpoints API
- Usar variables de entorno para configuración sensible
- Configurar CORS apropiadamente
- Implementar logging de seguridad

### Variables de Entorno Recomendadas
Crear archivo `.env`:
```
FLASK_ENV=production
SECRET_KEY=tu-clave-secreta-muy-segura-aqui
DATABASE_URL=sqlite:///sariis.db
DEBUG=False
SESSION_COOKIE_SECURE=True
```

---

## 🐛 Solución de Problemas

### Error: "ModuleNotFoundError: No module named 'flask'"
```bash
pip install -r requirements.txt
```

### Error: "Port 5000 already in use"
```bash
python app.py --port 5001
```

### Base de datos no se crea
La BD se crea automáticamente en la primera ejecución. Si hay problema:
```bash
rm sariis.db
python app.py
```

---

## 📞 Soporte

Para reportar bugs o sugerir mejoras, contacta al equipo de desarrollo.

---

## 📄 Licencia

Proyecto desarrollado para el Instituto Tecnológico de Minatitlán.

---

## 👥 Equipo de Desarrollo

**SARIIS Versión Oficial 2026** - Abril 2026
Desarrollado para TecNM Minatitlán

Si no quieres “activar” el entorno, también puedes ejecutar directo con:

```bash
.\.venv\Scripts\python app.py
```

### Si NO tienes `.venv/` (primera vez en otra PC)

```bash
py -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python app.py
```

Abre en el navegador:

- `http://127.0.0.1:5000/`

## Rutas disponibles

- `/` login
- `/alumno`
- `/docente`
- `/direccion` (admin)
- `/jefe-mantenimiento` (jefe)
- `/tecnico`
- `/logout`

---

*Sistema completamente funcional con todas las características implementadas y probadas para el entorno institucional.*


## Notas

- En PowerShell, si encadenas comandos, usa `;` (por ejemplo: `comando1; comando2`). No todos los entornos aceptan `&&`.

