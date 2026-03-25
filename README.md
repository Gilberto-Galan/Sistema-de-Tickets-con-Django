# Sistema de Tickets con Django (Local + SQLite)

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.x-0C4B33?logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)
![Bootstrap](https://img.shields.io/badge/UI-Bootstrap%205-7952B3?logo=bootstrap&logoColor=white)
![Pytest](https://img.shields.io/badge/Tests-pytest-0A9EDC?logo=pytest&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Local%20Development-2E7D32)

Proyecto de mesa de ayuda (helpdesk) para uso local con Django y SQLite.
Incluye autenticacion, CRUD de tickets, comentarios, adjuntos, filtros y panel dashboard.

## 1) Stack usado

- Python 3.11+ (tu entorno actual puede ser 3.13)
- Django 5
- SQLite (base de datos local)
- Bootstrap 5 + CSS personalizado
- pytest + pytest-django

## 2) Estructura principal

```text
ticket_system/
  manage.py
  requirements.txt
  ticket_system/
    settings.py
    urls.py
  tickets/
    models.py
    views.py
    forms.py
    urls.py
  templates/
    base.html
    registration/login.html
    tickets/
  static/css/styles.css
```

## 3) Instalacion en venv (Windows PowerShell)

Desde la carpeta `ticket_system`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 4) Migraciones y usuario admin

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

## 5) Ejecutar el proyecto

```powershell
python manage.py runserver
```

Abrir en navegador:

- App: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/
- Login: http://127.0.0.1:8000/accounts/login/

## 6) Roles recomendados

Puedes usar grupos de Django Admin:

- `Admin`: control total
- `Agente`: gestiona tickets y comentarios internos
- `Cliente`: crea tickets y comenta

Nota: en esta version base, el control fino por grupos puede ampliarse con permisos personalizados.

## 7) Tests

```powershell
pytest
```

## 8) Que hace cada modulo

- `tickets/models.py`:
  - `Ticket`: entidad principal del caso de soporte.
  - `Comment`: historial de conversacion por ticket.
  - `Attachment`: archivos asociados al ticket.
- `tickets/views.py`:
  - Dashboard y CRUD del ticket.
  - Endpoints para agregar comentarios y adjuntos.
- `tickets/forms.py`:
  - Formularios de tickets, comentarios y archivos.
- `templates/`:
  - Vistas HTML del sistema.
- `static/css/styles.css`:
  - Tema visual profesional, adaptable a desktop y mobile.

## 9) Problemas comunes

- Error de activacion de scripts en PowerShell:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

- Si no reconoce `python`, prueba con `py`:

```powershell
py -m venv .venv
```
