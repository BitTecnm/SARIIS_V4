from __future__ import annotations

from flask import Flask, redirect, render_template, url_for, request, session, jsonify
from functools import wraps
from db import (
    init_db,
    verify_login,
    crear_reporte,
    obtener_reportes_usuario,
    obtener_analiticas_admin,
    obtener_reportes_creados_por_buckets,
    obtener_todos_reportes_admin,
    actualizar_estado_reporte,
    ESTADOS_REPORTE_VALIDOS,
)


def create_app() -> Flask:
    app = Flask(
        __name__,
        template_folder="templates",
        static_folder="statics",
        static_url_path="/statics",
    )
    app.secret_key = "sariis-secret-key-2026"  # Cambiar en producción

    # Inicializar BD
    init_db()

    # Decorador para proteger rutas
    def require_login(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if "user_id" not in session:
                return redirect(url_for("login"))
            return f(*args, **kwargs)
        return decorated_function

    def require_roles(*allowed_roles):
        def decorator(f):
            @wraps(f)
            def decorated_function(*args, **kwargs):
                if "user_id" not in session:
                    return redirect(url_for("login"))
                if session.get("rol") not in allowed_roles:
                    # Cada rol vuelve a su área (admin → /admin, no siempre /panel).
                    return redirect(get_redirect_url(session.get("rol", "Estudiante")))
                return f(*args, **kwargs)
            return decorated_function
        return decorator

    @app.get("/")
    def login():
        if "user_id" in session:
            # Si ya está logueado, ir al dashboard según rol
            redirect_url = get_redirect_url(session.get("rol", "Estudiante"))
            return redirect(redirect_url)
        return render_template("login.html")

    # Función para mapear rol a ruta
    def get_redirect_url(rol):
        role_routes = {
            "Estudiante": "/panel",
            "docente": "/panel",
            "admin": "/admin",
            "tecnico": "/tecnico",
            "jefe": "/jefe-mantenimiento",
        }
        return role_routes.get(rol, "/panel")

    @app.post("/api/login")
    def api_login():
        """API para autenticar usuario"""
        data = request.get_json()
        numero_control = data.get("numero_control", "").strip()
        password = data.get("password", "").strip()
        access_mode = data.get("access_mode", "user").strip()

        if not numero_control or not password:
            return jsonify({"success": False, "message": "Credenciales inválidas"}), 400

        user = verify_login(numero_control, password)
        if user:
            user_role = user["roles"]
            if access_mode == "admin" and user_role != "admin":
                return jsonify({"success": False, "message": "Este acceso es solo para administradores"}), 403
            if access_mode == "user" and user_role == "admin":
                return jsonify({"success": False, "message": "Los administradores deben ingresar desde Acceso administrativo"}), 403

            session["user_id"] = user["id"]
            session["numero_control"] = user["numero_control"]
            session["nombre"] = user["nombre"]
            session["rol"] = user_role
            session["carrera"] = user["carrera"]
            session["correo_institucional"] = user["correo_institucional"]
            session["created_at"] = user["created_at"]
            redirect_url = get_redirect_url(user_role)
            return jsonify({
                "success": True,
                "message": "Login exitoso",
                "redirect": redirect_url
            })
        
        return jsonify({"success": False, "message": "Número de control o contraseña incorrectos"}), 401

    @app.get("/panel")
    @require_login
    def panel():
        # El administrador no usa el panel de usuario; evita confusiones con el botón Atrás del navegador.
        if session.get("rol") == "admin":
            return redirect(url_for("admin_home"))
        return render_template("paginas/dashboard.html", user=dict(session))

    @app.get("/mis-reportes")
    @require_login
    def mis_reportes():
        """Página para ver todos los reportes del usuario"""
        if session.get("rol") == "admin":
            return redirect(url_for("admin_reportes"))
        reportes = obtener_reportes_usuario(session["user_id"])
        return render_template("paginas/mis_reportes.html", user=dict(session), reportes=reportes)

    @app.get("/ayuda")
    @require_login
    def ayuda():
        """Centro de ayuda para usuarios del sistema"""
        return render_template("paginas/ayuda.html", user=dict(session))

    @app.get("/admin/dashboard")
    @require_roles("admin")
    def admin_dashboard():
        """Compatibilidad: dashboard admin antiguo"""
        return redirect(url_for("admin_home"))

    @app.get("/admin")
    @require_roles("admin")
    def admin_home():
        """Inicio administrativo con módulos"""
        return render_template("paginas/admin_home.html", user=dict(session))

    @app.get("/direccion")
    @require_roles("admin")
    def direccion():
        # Render inicial con datos reales (el frontend se actualiza en tiempo real vía JS)
        data = obtener_analiticas_admin()
        data["creados_buckets"] = obtener_reportes_creados_por_buckets()
        return render_template("paginas/analytics.html", analytics_data=data)

    @app.get("/admin/reportes")
    @require_roles("admin")
    def admin_reportes():
        """Gestión de todos los reportes del sistema (solo admin)."""
        reportes = obtener_todos_reportes_admin()
        return render_template(
            "paginas/admin_reportes.html",
            user=dict(session),
            reportes=reportes,
        )

    @app.get("/jefe-mantenimiento")
    @require_roles("admin", "jefe")
    def jefe_mantenimiento():
        return render_template("paginas/jefe_dashboard.html")

    @app.get("/tecnico")
    @require_login
    def tecnico():
        return render_template("paginas/agenda.html")

    @app.get("/logout")
    def logout():
        session.clear()
        return redirect(url_for("login"))

    @app.post("/api/reportes")
    @require_login
    def crear_nuevo_reporte():
        """Endpoint para crear un nuevo reporte"""
        data = request.get_json()
        titulo = data.get("titulo", "").strip()
        area = data.get("area", "").strip() or None
        edificio = data.get("edificio", "").strip() or None
        descripcion = data.get("descripcion", "").strip() or None

        if not titulo:
            return jsonify({"success": False, "message": "El título es obligatorio"}), 400

        try:
            reporte_id = crear_reporte(
                session["user_id"], titulo, area, edificio, descripcion
            )
            return jsonify({
                "success": True,
                "message": "Reporte creado exitosamente",
                "reporte_id": reporte_id
            }), 201
        except Exception as e:
            return jsonify({"success": False, "message": str(e)}), 500

    @app.get("/api/reportes")
    @require_login
    def obtener_mis_reportes():
        """Obtiene los reportes del usuario logueado"""
        reportes = obtener_reportes_usuario(session["user_id"])
        return jsonify({"success": True, "reportes": reportes})

    @app.get("/api/reportes/recientes/<int:limite>")
    @require_login
    def obtener_reportes_recientes(limite):
        """Obtiene los últimos N reportes del usuario"""
        reportes = obtener_reportes_usuario(session["user_id"])
        return jsonify({"success": True, "reportes": reportes[:limite]})

    @app.get("/api/admin/analytics")
    @require_roles("admin")
    def api_admin_analytics():
        """Métricas globales en tiempo real para analíticas (admin)"""
        year_raw = request.args.get("year")
        month_raw = request.args.get("month")
        period_raw = request.args.get("period", "all")

        year = None
        month = None
        month_start = None
        month_end = None
        try:
            if year_raw:
                year = int(year_raw)
        except ValueError:
            year = None

        try:
            if month_raw and month_raw not in ("all", "todos"):
                month = int(month_raw)
        except ValueError:
            month = None

        period = (period_raw or "all").strip()
        if month is None:
            if period == "ene_jun":
                month_start, month_end = 1, 6
            elif period == "ago_dic":
                month_start, month_end = 8, 12
            elif period == "verano":
                month_start, month_end = 7, 7

        data = obtener_analiticas_admin(year=year, month=month, month_start=month_start, month_end=month_end)
        buckets = obtener_reportes_creados_por_buckets(year=year, month=month, month_start=month_start, month_end=month_end)
        data["creados_buckets"] = buckets
        buckets_total = sum(len(v) for v in buckets.values()) if isinstance(buckets, dict) else 0
        data["filtro"] = {
            "year": year,
            "month": month_raw or "all",
            "period": period,
            "buckets_total": buckets_total,
        }
        return jsonify({"success": True, "data": data})

    @app.get("/api/admin/reportes")
    @require_roles("admin")
    def api_admin_list_reportes():
        """Lista completa de reportes para el panel admin."""
        return jsonify({"success": True, "reportes": obtener_todos_reportes_admin()})

    @app.route("/api/admin/reportes/<int:rid>", methods=["PATCH"])
    @require_roles("admin")
    def api_admin_patch_reporte(rid):
        """Actualiza el estado de un reporte (Pendiente, En Proceso, Resuelto)."""
        data = request.get_json() or {}
        estado = (data.get("estado") or "").strip()
        if estado not in ESTADOS_REPORTE_VALIDOS:
            return jsonify(
                {
                    "success": False,
                    "message": f"Estado no válido. Use: {', '.join(sorted(ESTADOS_REPORTE_VALIDOS))}",
                }
            ), 400
        if not actualizar_estado_reporte(rid, estado):
            return jsonify({"success": False, "message": "Reporte no encontrado"}), 404
        return jsonify({"success": True, "message": "Estado actualizado", "id": rid, "estado": estado})

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)

