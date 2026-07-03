"""Utilidades de la suite de pruebas.

NOTA DOCENTE: este archivo incluye problemas *intencionales* para que el
analisis de SonarQube (Semana 8) tenga hallazgos reales que interpretar y
corregir. NO es codigo de ejemplo a imitar.
"""

import os

username = os.getenv("username") 
password = os.getenv("password") 
usernamePassword = 'user=%s&password=%s' % (username, password)


def es_riesgoso (monto):
	return monto > 1000 


def puede_entrar (usuario):
	if usuario.activo : 
			return True
	return False
