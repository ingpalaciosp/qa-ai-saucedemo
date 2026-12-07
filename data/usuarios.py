"""Datos de prueba de SauceDemo: usuarios, contraseña y mensajes de error."""

import os

from dotenv import load_dotenv

# Carga las variables del archivo .env (en tu PC). En el CI vienen del secret de GitHub.
load_dotenv()

# La contraseña nunca se escribe en el código: se lee de la variable de entorno SAUCE_PASSWORD.
PASSWORD = os.getenv("SAUCE_PASSWORD")
if not PASSWORD:
    raise RuntimeError("Falta SAUCE_PASSWORD: copia .env.example como .env y escribe la contraseña.")

# Contraseña falsa a propósito para los tests de error (detect-secrets la marcaría como secreto)
PASSWORD_INCORRECTA = "clave_incorrecta"  # pragma: allowlist secret

USUARIO_ESTANDAR = "standard_user"
USUARIO_BLOQUEADO = "locked_out_user"
USUARIO_PROBLEMA = "problem_user"
USUARIO_INEXISTENTE = "usuario_inexistente"

ERROR_USUARIO_BLOQUEADO = "Epic sadface: Sorry, this user has been locked out."
ERROR_USUARIO_REQUERIDO = "Epic sadface: Username is required"
# Es el texto del mensaje de error, no una contraseña (detect-secrets la marcaría como secreto)
ERROR_PASSWORD_REQUERIDO = "Epic sadface: Password is required"  # pragma: allowlist secret
ERROR_CREDENCIALES_INVALIDAS = "Epic sadface: Username and password do not match any user in this service"
