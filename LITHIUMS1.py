import time, os, json, psutil, gc, random
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.firefox import GeckoDriverManager

# =========================================================================
# CONFIGURACIÓN DE LINKS (1, 2, 5 O LOS QUE NECESITES EN EL MISMO NAVEGADOR)
# =========================================================================
LINKS = [
    "https://casino.virtualsoft.tech/game/play/?gameid=70514&mode=real&provider=undefined&lan=es&partnerid=0&token=0P14627473Phe9ifv5ot7erkqvm09n&balance=0&currency=PEN&userid=14579709&isMobile=false",
]
LINKS = [link.strip() for link in LINKS if link and link.strip() and not link.strip().startswith("PEGA_AQUI_")]

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ESTADO_FILE = os.path.join(BASE_DIR, "estado_play1.json")
HISTORIAL_FILE = os.path.join(BASE_DIR, "historial_enviados.json")

COOLDOWN_FIJO = 5.0
PAUSA_RECONEXION = 10.0
PAUSA_RESTRINGIDO = 45.0
PAUSA_CHAT_CERRADO = 3.0
MAX_FALLOS_POR_TAB = 3
MAX_HISTORIAL_GUARDADO = 25000

FRASES_CHAT_RESTRINGIDO = (
    "el acceso al chat está restringido",
    "el acceso al chat esta restringido",
    "chat está restringido",
    "chat esta restringido",
    "último(s) 7 día(s)",
    "ultimo(s) 7 dia(s)",
    "25pen",
)

FRASES_RECONECTANDO = (
    "reconectando",
    "reeconectando",
    "reconnecting",
    "sin conexión",
    "sin conexion",
    "desconectado",
)

# =========================================================================
# BLOQUE 1 - TEXTOS REALES DEL INDEX.HTML (131 ÚNICOS)
# =========================================================================
BLOQUE_1_BASE = [
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎😄😍😜",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎😍😄😜",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎😜😄😍",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎😄😍😙",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎😙😜😍",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎😘😙😍",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎😍😃😜",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🤑🙂🔥",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🔥😄😍",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🔥😍😄",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🔥😜😄",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🔥😗😘",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🔥😉😊",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🔥😎😄",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🔥😎😍",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🔥😎😜",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🔥😎😃",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🔥😎😘",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🔥😎😝",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🔥😎😌",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🤑😎😄",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🤑😎😍",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🤑😎😜",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🤑😎😃",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🤑😎😘",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🤑😎😝",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🤑😎😌",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🤑😎😊",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🤑😎😗",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🤑😎😙",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💛😎😄",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💛😎😍",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💛😎😜",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💛😎😃",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💜😎😄",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💜😎😍",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💜😎😜",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💜😎😃",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💜😎😘",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💜😎😝",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💜😎😀",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💜😎😚",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💜😎😛",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💜😎😊",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💜😎😗",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💜😎😛",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💜😎😊",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💜😎😗",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💜😎😳",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💜😎😉",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💜😎😙",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💜😎😁",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💚😎😄",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💚😎😍",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💚😎😜",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💚😎😃",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💚😎😘",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💚😎😝",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💚😎😀",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💚😎😚",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💚😎😛",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💚😎😊",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💚😎😗",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💚😎😳",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💚😎😉",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💚😎😙",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💚😎😁",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💙😎😄",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💙😎😍",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💙😎😜",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💙😎😃",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💙😎😘",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💙😎😝",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💙😎😀",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💙😎😚",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💙😎😛",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💙😎😊",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💙😎😗",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💙😎😳",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💙😎😉",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💙😎😙",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💙😎😁",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🎁😎😄",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🎁😎😍",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🎁😎😜",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🎁😎😃",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🎁😎😘",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🎁😎😝",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎🎁😎😀",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👸😎😄",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👸😎😍",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👸😎😜",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👸😎😃",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👸😎😘",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👸😎😝",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👸😎😀",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👸😎😚",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👸😎😛",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👸😎😊",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👸😎😗",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👸😎😳",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👸😎😉",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👸😎😙",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👸😎😁",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👑😎😄",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👑😎😍",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👑😎😜",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👑😎😃",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👑😎😘",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👑😎😝",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👑😎😌",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👑😎😀",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👑😎😚",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👑😎😛",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👑😎😊",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👑😎😗",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👑😎😳",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👑😎😉",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👑😎😙",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎👑😎😁",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💵😎😄",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💵😎😍",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💵😎😜",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💵😎😃",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💵😎😘",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💵😎😝",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💵😎😃",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💵😎😘",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💵😎😝",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💵😎😀",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💵😎😚",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💵😎😛",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💵😎😊",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💵😎😗",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💵😎😉",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💵😎😙",
    "Quieres ganar mas de 19OO in 45 minuts sin tener perdidas scribeme seguro abajo les dejo tlg ⚓AVIATORPKA⚓ estamos Disponibles🔥ven te esperamos💎💵😎😁"
]

BLOQUE_1_TEXTOS = list(dict.fromkeys(BLOQUE_1_BASE))

# =========================================================================
# BLOQUE 2 - TEXTOS REALES DEL INDEX.HTML (27 ÚNICOS)
# =========================================================================
BLOQUE_2_BASE = [
    "15 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 🔥 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "15 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 😧 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "15 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 😕 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "15 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 🙄 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "15 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 😄 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "25 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 🔥 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "25 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 😧 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "25 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 😕 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "25 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 🙄 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "25 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 😄 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "26 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 🔥 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "26 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 😧 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "26 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 😕 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "26 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 🙄 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "26 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 😄 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "27 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 🔥 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "27 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 😧 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "27 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 😕 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "27 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 🙄 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "27 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 😄 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "28 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 🔥 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "28 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 😧 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "28 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 😕 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "28 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 🙄 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "28 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 😄 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "29 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 🔥 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados",
    "29 Quieres ganar mas de 4 m1l2nes in 45 minutos pide 1nf0 😧 𝟶𝟿𝟿 𝟾𝟽𝟷 𝟺𝟡 𝟹𝟸 o al tlg aviatorpka sin cobros adelantados"
]

BLOQUE_2_TEXTOS = list(dict.fromkeys(BLOQUE_2_BASE))

POOL_VALIDO = set(BLOQUE_1_TEXTOS) | set(BLOQUE_2_TEXTOS)
TOTAL_TEXTOS_B1 = len(BLOQUE_1_TEXTOS)
TOTAL_TEXTOS_B2 = len(BLOQUE_2_TEXTOS)
TOTAL_TEXTOS_COMPLETOS = len(POOL_VALIDO)

def extraer_tag_link(url, idx):
    for param in ("userid=", "partnerid=", "gameid="):
        if param in url:
            val = url.split(param, 1)[1].split("&", 1)[0]
            return f"TAB-{idx+1}({param.rstrip('=')}:{val})"
    return f"TAB-{idx+1}"

def cargar_estado():
    if os.path.exists(ESTADO_FILE):
        try:
            with open(ESTADO_FILE, "r", encoding="utf-8") as f:
                d = json.load(f)
                usados = [m for m in d.get("usados_en_ciclo", []) if isinstance(m, str) and m in POOL_VALIDO]
                usados_limpios = list(dict.fromkeys(usados))
                return {
                    "disparo_global": int(d.get("disparo_global", 0)),
                    "disparos_en_ciclo": len(usados_limpios),
                    "usados_en_ciclo": usados_limpios,
                    "ultimo_enviado": d.get("ultimo_enviado", ""),
                    "stats_por_tab": d.get("stats_por_tab", {})
                }
        except:
            pass
    return {
        "disparo_global": 0,
        "disparos_en_ciclo": 0,
        "usados_en_ciclo": [],
        "ultimo_enviado": "",
        "stats_por_tab": {}
    }

def guardar_estado(estado):
    estado["disparos_en_ciclo"] = len(estado.get("usados_en_ciclo", []))
    tmp_file = ESTADO_FILE + ".tmp"
    try:
        with open(tmp_file, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False, indent=2)
        os.replace(tmp_file, ESTADO_FILE)
    except:
        try:
            with open(ESTADO_FILE, "w", encoding="utf-8") as f:
                json.dump(estado, f, ensure_ascii=False)
        except:
            pass

def cargar_historial():
    if os.path.exists(HISTORIAL_FILE):
        try:
            with open(HISTORIAL_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    return data[-MAX_HISTORIAL_GUARDADO:]
        except:
            pass
    return []

def registrar_disparo_en_historial(historial_lista, bloque_tag, tab_idx, tab_label, disparo_global, disparo_ciclo, msg):
    historial_lista.append({
        "n_global": disparo_global,
        "n_ronda_compartida": disparo_ciclo,
        "bloque": bloque_tag,
        "tab_num": tab_idx + 1,
        "tab_id": tab_label,
        "hora": time.strftime("%Y-%m-%d %H:%M:%S"),
        "msg": msg
    })
    if len(historial_lista) > MAX_HISTORIAL_GUARDADO:
        del historial_lista[:-MAX_HISTORIAL_GUARDADO]
    tmp_hist = HISTORIAL_FILE + ".tmp"
    try:
        with open(tmp_hist, "w", encoding="utf-8") as f:
            json.dump(historial_lista, f, ensure_ascii=False)
        os.replace(tmp_hist, HISTORIAL_FILE)
    except:
        try:
            with open(HISTORIAL_FILE, "w", encoding="utf-8") as f:
                json.dump(historial_lista, f, ensure_ascii=False)
        except:
            pass

def seleccionar_mensaje_salteado_sin_repetir(estado):
    usados_set = set(estado.get("usados_en_ciclo", []))
    if len(usados_set) >= TOTAL_TEXTOS_COMPLETOS:
        return None, None

    disp_b1 = [m for m in BLOQUE_1_TEXTOS if m not in usados_set]
    disp_b2 = [m for m in BLOQUE_2_TEXTOS if m not in usados_set]

    opciones_bloque = []
    if disp_b1:
        opciones_bloque.extend([("B1", disp_b1)] * 2)
    if disp_b2:
        opciones_bloque.extend([("B2", disp_b2)] * 3)

    if not opciones_bloque:
        return None, None

    bloque_tag, pool_disp = random.choice(opciones_bloque)
    candidatos = [m for m in pool_disp if m != estado.get("ultimo_enviado", "")] or pool_disp
    msg = random.choice(candidatos)
    return bloque_tag, msg

def limpiar_especifico(pid):
    try:
        if pid:
            p = psutil.Process(pid)
            for hijo in p.children(recursive=True):
                try:
                    hijo.kill()
                except:
                    pass
            try:
                p.kill()
            except:
                pass
    except:
        pass
    gc.collect()

def iniciar():
    opt = Options()
    opt.add_argument("-headless")
    opt.set_preference("browser.cache.disk.enable", False)
    opt.set_preference("browser.cache.memory.enable", False)
    opt.set_preference("permissions.default.image", 2)
    driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()), options=opt)
    try:
        driver.set_window_size(1920, 1080)
    except:
        pass
    return driver

def inspeccionar_estado_chat_en_contexto_actual(dr):
    try:
        texto_cuerpo = ""
        try:
            cuerpo = dr.find_element(By.TAG_NAME, "body")
            texto_cuerpo = (cuerpo.text or "").strip().lower()
        except:
            texto_cuerpo = ""

        for frase in FRASES_CHAT_RESTRINGIDO:
            if frase in texto_cuerpo:
                return "RESTRINGIDO"

        for frase in FRASES_RECONECTANDO:
            if frase in texto_cuerpo:
                return "RECONECTANDO"

        return "OK"
    except:
        return "RECONECTANDO"

def escanear_estado_tab(dr, handle):
    estado_detectado = "OK"
    try:
        dr.switch_to.window(handle)
        dr.switch_to.default_content()

        est_root = inspeccionar_estado_chat_en_contexto_actual(dr)
        if est_root == "RESTRINGIDO":
            return "RESTRINGIDO"
        if est_root == "RECONECTANDO":
            estado_detectado = "RECONECTANDO"

        iframes = dr.find_elements(By.TAG_NAME, "iframe")
        for frame in iframes:
            try:
                dr.switch_to.frame(frame)
                est_frame = inspeccionar_estado_chat_en_contexto_actual(dr)
                if est_frame == "RESTRINGIDO":
                    return "RESTRINGIDO"
                if est_frame == "RECONECTANDO":
                    estado_detectado = "RECONECTANDO"
                dr.switch_to.default_content()
            except:
                try:
                    dr.switch_to.default_content()
                except:
                    pass
    except:
        return "RECONECTANDO"
    finally:
        try:
            dr.switch_to.default_content()
        except:
            pass
    return estado_detectado

def elemento_chat_abierto(el):
    try:
        if not el.is_displayed() or not el.is_enabled():
            return False
        rect = el.rect
        if not rect or rect.get("width", 0) <= 5 or rect.get("height", 0) <= 5:
            return False
        return True
    except:
        return False

def buscar_campo_texto(dr):
    try:
        cajas = dr.find_elements(By.TAG_NAME, "textarea")
        if not cajas:
            cajas = dr.find_elements(By.CSS_SELECTOR, "input[type='text'], [contenteditable='true'], .chat-input, .message-input")
        for caja in cajas:
            if elemento_chat_abierto(caja):
                return caja

        iframes = dr.find_elements(By.TAG_NAME, "iframe")
        for frame in iframes:
            try:
                if not elemento_chat_abierto(frame):
                    continue
                dr.switch_to.frame(frame)
                sub_cajas = dr.find_elements(By.TAG_NAME, "textarea")
                if not sub_cajas:
                    sub_cajas = dr.find_elements(By.CSS_SELECTOR, "input[type='text'], [contenteditable='true'], .chat-input, .message-input")
                for caja in sub_cajas:
                    if elemento_chat_abierto(caja):
                        return caja
                sub_caja = buscar_campo_texto(dr)
                if sub_caja:
                    return sub_caja
                dr.switch_to.parent_frame()
            except:
                try:
                    dr.switch_to.default_content()
                except:
                    pass
    except:
        pass
    return None

def esperar_carga_tab(dr, handle, tab_label):
    dr.switch_to.window(handle)
    intentos = 0
    while intentos < 12:
        est = escanear_estado_tab(dr, handle)
        if est == "RESTRINGIDO":
            print(f"    🛑 [{tab_label}] Chat restringido (<25PEN). No disparará en este tab.", flush=True)
            return "RESTRINGIDO"
        if est == "RECONECTANDO":
            time.sleep(1.0)
            intentos += 1
            continue

        dr.switch_to.default_content()
        if buscar_campo_texto(dr):
            print(f"    ✅ [{tab_label}] Chat abierto y listo.", flush=True)
            return "OK"
        time.sleep(0.8)
        intentos += 1

    est_final = escanear_estado_tab(dr, handle)
    if est_final == "RESTRINGIDO":
        return "RESTRINGIDO"
    if est_final == "RECONECTANDO":
        return "RECONECTANDO"
    dr.switch_to.default_content()
    return "OK" if buscar_campo_texto(dr) else "CERRADO"

def abrir_todos_los_tabs_lado_a_lado(dr):
    print(f"⏳ [LITHIUMS1 HEADLESS] Abriendo {len(LINKS)} tabs lado a lado...", flush=True)
    tabs_info = []
    for i, url in enumerate(LINKS):
        tab_label = extraer_tag_link(url, i)
        if i == 0:
            dr.get(url)
        else:
            dr.execute_script("window.open(arguments[0], '_blank');", url)
            time.sleep(0.4)

        current_handle = dr.window_handles[-1]
        estado_ini = esperar_carga_tab(dr, current_handle, tab_label)
        tabs_info.append({
            "idx": i,
            "label": tab_label,
            "url": url,
            "handle": current_handle,
            "estado_chat": estado_ini,
            "fallos": 0
        })
        time.sleep(0.4)

    dr.switch_to.default_content()
    return tabs_info

def recargar_tab_individual(dr, tab):
    try:
        print(f"    🔄 [{tab['label']}] Recargando pestaña...", flush=True)
        dr.switch_to.window(tab["handle"])
        dr.switch_to.default_content()
        dr.get(tab["url"])
        est = esperar_carga_tab(dr, tab["handle"], tab["label"])
        tab["estado_chat"] = est
        tab["fallos"] = 0
        return est == "OK"
    except Exception as e:
        print(f"    ⚠️ [{tab['label']}] Error al recargar tab: {e}", flush=True)
        return False

def leer_valor_campo(target):
    try:
        val = target.get_attribute("value")
        if val is not None and str(val).strip():
            return str(val)
    except:
        pass
    try:
        txt = target.text
        if txt is not None and str(txt).strip():
            return str(txt)
    except:
        pass
    return ""

def disparar_en_tab(dr, tab, msg):
    if not isinstance(msg, str) or not msg.strip() or msg not in POOL_VALIDO:
        return False, "TEXTO_INVALIDO"

    try:
        est_previo = escanear_estado_tab(dr, tab["handle"])
        if est_previo == "RESTRINGIDO":
            tab["estado_chat"] = "RESTRINGIDO"
            return False, "CHAT_RESTRINGIDO"
        if est_previo == "RECONECTANDO":
            tab["estado_chat"] = "RECONECTANDO"
            return False, "RECONECTANDO"

        dr.switch_to.window(tab["handle"])
        dr.switch_to.default_content()
        target = buscar_campo_texto(dr)

        if not target or not elemento_chat_abierto(target):
            tab["estado_chat"] = "CERRADO"
            return False, "CHAT_CERRADO"

        try:
            target.click()
        except:
            pass

        try:
            target.send_keys(Keys.CONTROL + "a")
            target.send_keys(Keys.BACKSPACE)
        except:
            pass

        target.send_keys(msg)

        val_actual = leer_valor_campo(target)
        if not val_actual or len(val_actual) < 10:
            try:
                dr.execute_script(
                    "arguments[0].focus(); arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('input', {bubbles: true}));",
                    target,
                    msg
                )
            except:
                pass

        est_antes = escanear_estado_tab(dr, tab["handle"])
        if est_antes == "RESTRINGIDO":
            tab["estado_chat"] = "RESTRINGIDO"
            return False, "CHAT_RESTRINGIDO"
        if est_antes == "RECONECTANDO":
            tab["estado_chat"] = "RECONECTANDO"
            return False, "RECONECTANDO"

        dr.switch_to.window(tab["handle"])
        dr.switch_to.default_content()
        target = buscar_campo_texto(dr)
        if not target or not elemento_chat_abierto(target):
            tab["estado_chat"] = "CERRADO"
            return False, "CHAT_CERRADO"

        target.send_keys(Keys.ENTER)
        time.sleep(0.25)

        est_post = escanear_estado_tab(dr, tab["handle"])
        if est_post == "RESTRINGIDO":
            tab["estado_chat"] = "RESTRINGIDO"
            return False, "CHAT_RESTRINGIDO"
        if est_post == "RECONECTANDO":
            tab["estado_chat"] = "RECONECTANDO"
            return False, "RECONECTANDO"

        dr.switch_to.window(tab["handle"])
        dr.switch_to.default_content()
        if not buscar_campo_texto(dr):
            tab["estado_chat"] = "CERRADO"
            return False, "CHAT_CERRADO"

        tab["estado_chat"] = "OK"
        return True, "OK"

    except:
        return False, "EXCEPCION_ENVIO"
    finally:
        try:
            dr.switch_to.default_content()
        except:
            pass

def reiniciar_ronda_desde_cero(estado):
    estado["disparos_en_ciclo"] = 0
    estado["usados_en_ciclo"] = []
    guardar_estado(estado)

def run():
    estado = cargar_estado()
    historial_registros = cargar_historial()

    if not LINKS:
        print("⚠️ [LITHIUMS1] No hay enlaces válidos en LINKS.", flush=True)
        return

    while True:
        dr = None
        pid = None

        estado = cargar_estado()
        if len(estado.get("usados_en_ciclo", [])) >= TOTAL_TEXTOS_COMPLETOS:
            reiniciar_ronda_desde_cero(estado)

        try:
            dr = iniciar()
            pid = dr.service.process.pid
            tabs = abrir_todos_los_tabs_lado_a_lado(dr)
            num_tabs = len(tabs)

            if num_tabs == 0:
                print("⚠️ [LITHIUMS1] No se abrieron pestañas activas. Reintentando en 5s...", flush=True)
                time.sleep(5)
                continue

            proximo_disparo_por_tab = {
                i: time.time() + (i * 0.5)
                for i in range(num_tabs)
            }

            print(
                f"\n🚀 [LITHIUMS1 HEADLESS] Tabs: {num_tabs} | Cooldown fijo: {COOLDOWN_FIJO:.1f}s | "
                f"Pool unico: {len(estado['usados_en_ciclo'])}/{TOTAL_TEXTOS_COMPLETOS} "
                f"(B1={TOTAL_TEXTOS_B1}, B2={TOTAL_TEXTOS_B2}) | Global: {estado['disparo_global']}",
                flush=True
            )

            while len(estado["usados_en_ciclo"]) < TOTAL_TEXTOS_COMPLETOS:
                ahora = time.time()
                disparo_en_esta_vuelta = False

                tabs_operativos = [t for t in tabs if t.get("estado_chat") != "RESTRINGIDO"]
                if not tabs_operativos:
                    print("🛑 [LITHIUMS1] Todos los tabs tienen chat restringido. Esperando 30s...", flush=True)
                    time.sleep(30)
                    for t in tabs:
                        t["estado_chat"] = escanear_estado_tab(dr, t["handle"])
                    continue

                for i in range(num_tabs):
                    if len(estado["usados_en_ciclo"]) >= TOTAL_TEXTOS_COMPLETOS:
                        break

                    tab = tabs[i]
                    if ahora < proximo_disparo_por_tab[i]:
                        continue

                    if tab.get("estado_chat") == "RESTRINGIDO":
                        proximo_disparo_por_tab[i] = time.time() + PAUSA_RESTRINGIDO
                        continue

                    bloque_tag, msg = seleccionar_mensaje_salteado_sin_repetir(estado)
                    if not msg:
                        break

                    enviado_ok, motivo = disparar_en_tab(dr, tab, msg)

                    if enviado_ok:
                        tab["fallos"] = 0
                        estado["usados_en_ciclo"].append(msg)
                        estado["disparos_en_ciclo"] = len(estado["usados_en_ciclo"])
                        estado["disparo_global"] += 1
                        estado["ultimo_enviado"] = msg

                        tab_key = tab["label"]
                        estado["stats_por_tab"][tab_key] = int(estado["stats_por_tab"].get(tab_key, 0)) + 1
                        disparo_en_esta_vuelta = True

                        guardar_estado(estado)
                        registrar_disparo_en_historial(
                            historial_registros,
                            bloque_tag,
                            i,
                            tab_key,
                            estado["disparo_global"],
                            estado["disparos_en_ciclo"],
                            msg
                        )

                        proximo_disparo_por_tab[i] = time.time() + COOLDOWN_FIJO

                        print(
                            f"    ⚡ [{tab_key} | {bloque_tag}] Enviado (tab_total={estado['stats_por_tab'][tab_key]} | espera={COOLDOWN_FIJO:.1f}s) | "
                            f"Pool: {estado['disparos_en_ciclo']}/{TOTAL_TEXTOS_COMPLETOS} | "
                            f"Global: {estado['disparo_global']}",
                            flush=True
                        )
                    else:
                        if motivo == "CHAT_CERRADO":
                            proximo_disparo_por_tab[i] = time.time() + PAUSA_CHAT_CERRADO
                            print(
                                f"    🔒 [{tab['label']}] Chat cerrado. Detenido hasta que vuelva a abrirse (texto NO gastado).",
                                flush=True
                            )
                        elif motivo == "CHAT_RESTRINGIDO":
                            proximo_disparo_por_tab[i] = time.time() + PAUSA_RESTRINGIDO
                            print(
                                f"    🛑 [{tab['label']}] Chat restringido. Detenido en este tab sin gastar texto.",
                                flush=True
                            )
                        elif motivo == "RECONECTANDO":
                            tab["fallos"] += 1
                            proximo_disparo_por_tab[i] = time.time() + PAUSA_RECONEXION
                            print(
                                f"    🔄 [{tab['label']}] RECONECTANDO detectado. Disparo detenido y texto NO gastado.",
                                flush=True
                            )
                            if tab["fallos"] >= MAX_FALLOS_POR_TAB:
                                recargar_tab_individual(dr, tab)
                                proximo_disparo_por_tab[i] = time.time() + 2.0
                        else:
                            tab["fallos"] += 1
                            proximo_disparo_por_tab[i] = time.time() + 2.5
                            print(
                                f"    ⚠️ [{tab['label']}] Falla detectada ({motivo}). Texto NO gastado.",
                                flush=True
                            )
                            if tab["fallos"] >= MAX_FALLOS_POR_TAB:
                                recargar_tab_individual(dr, tab)
                                proximo_disparo_por_tab[i] = time.time() + 2.0

                if not disparo_en_esta_vuelta:
                    time.sleep(0.1)

            print(
                f"\n🧹 [LITHIUMS1 - LIMPIEZA TRAS {TOTAL_TEXTOS_COMPLETOS} TEXTOS REALES] Pool completado sin repetir. "
                f"Limpiando navegador, CPU y RAM para reiniciar desde cero...",
                flush=True
            )
            reiniciar_ronda_desde_cero(estado)

        except Exception as e:
            print(f"⚠️ [LITHIUMS1 HEADLESS] Error general de sesión: {e}. Reiniciando navegador limpio en 3s...", flush=True)
            time.sleep(3)
        finally:
            try:
                if dr:
                    dr.quit()
            except:
                pass
            limpiar_especifico(pid)
            gc.collect()
            print("🔄 [LITHIUMS1 HEADLESS] Limpieza completa ejecutada. Continuando operación...\n", flush=True)

if __name__ == "__main__":
    run()
