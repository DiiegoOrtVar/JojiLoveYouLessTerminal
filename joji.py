"""
Joji - LOVE YOU LESS  |  Terminal Visualizer
=============================================
Replica del video con letra completa sincronizada al audio.

Requiere : pip install pygame
Uso      : python love_you_less_terminal.py
           python love_you_less_terminal.py ruta/cancion.mp3
"""

import sys
import time
import os

try:
    import pygame
    PYGAME_OK = True
except ImportError:
    PYGAME_OK = False

# ── Colores ANSI ───────────────────────────────────────────────────────────────
RESET  = "\033[0m"
GREEN  = "\033[92m"
WHITE  = "\033[97m"
RED    = "\033[91m"
PINK   = "\033[95m"
BOLD   = "\033[1m"
DIM    = "\033[2m"
YELLOW = "\033[93m"

# ── Letra sincronizada (timestamps en segundos, extraídos del LRC oficial) ─────
#
#  Formato: (tiempo_seg, texto, color, prefijo)
#
#  Timestamps LRC de referencia:
#  [00:25.11] [00:31.06] [00:37.12] [00:43.09] [00:47.57] [00:53.51]
#  [00:59.63] [01:05.64] [01:11.65] [01:17.67] [01:37.46] [01:43.21]
#  [01:49.22] [01:55.10] ...
#
LYRICS = [
    # ── Intro instrumental (0:00 – 0:25) ──────────────────────────────────────
    (0.00,  "EMOTIONAL_CORE_v4.0 — ONLINE",                              GREEN, "[SYS]"),
    (2.50,  "Scanning sector 0x5D53... OK",                               WHITE, ""),
    (3.50,  "Scanning sector 0x43F7... OK",                               WHITE, ""),
    (4.50,  "Scanning sector 0xF98E... OK",                               WHITE, ""),
    (5.50,  "Scanning sector 0xF3C4... OK",                               WHITE, ""),
    (6.50,  "Scanning sector 0x3148... OK",                               WHITE, ""),
    (7.50,  "Scanning sector 0x608F... OK",                               WHITE, ""),
    (8.50,  "Scanning sector 0xB8AF... OK",                               WHITE, ""),
    (9.50,  "Scanning sector 0xFA95... OK",                               WHITE, ""),
    (10.50, "Scanning sector 0xFAF5... OK",                               WHITE, ""),
    (11.50, "Scanning sector 0x1EF9... OK",                               WHITE, ""),
    (13.00, "",                                                            WHITE, ""),
    (13.50, "404 Error: LOVE NOT FOUND",                                   RED,   "[ERR]"),
    (15.50, "Dumping memory blocks...",                                    RED,   ""),
    (17.00, "",                                                            WHITE, ""),

    # ── Verse 1 ───────────────────────────────────────────────────────────────
    (25.11, "Keep getting less of you when I give you the best of me",    WHITE, "[LOG]"),
    (31.06, "Maybe my love is just too much",                              WHITE, "[LOG]"),
    (37.12, "Can't get enough of you, no, no, but you won't set me free", WHITE, "[LOG]"),
    (43.09, "You want me the more I don't show up",                        WHITE, "[LOG]"),

    # ── Pre-Chorus 1 ──────────────────────────────────────────────────────────
    (47.57, "When I'm ready, you're not ready",                            PINK,  "[♡]"),
    (53.51, "Tryna carry this love and it's heavy, yeah",                  PINK,  "[♡]"),

    # ── Chorus 1 ──────────────────────────────────────────────────────────────
    (59.63, "I'm obsessed, you're not sure",                               RED,   "[FATAL]"),
    (65.64, "If I love you less, will you love me more?",                  PINK,  "[♡]"),
    (71.65, "I pull back, you come forward",                               WHITE, "[LOG]"),
    (77.67, "If I love you less, will you love me more?",                  PINK,  "[♡]"),

    # ── Post-chorus ───────────────────────────────────────────────────────────
    (83.50, "(Ooh-ooh)",                                                   DIM,   "[OOH]"),
    (89.50, "(Ooh-ooh)",                                                   DIM,   "[OOH]"),

    # ── Verse 2 ───────────────────────────────────────────────────────────────
    (97.46, "Wasting my breath",                                           WHITE, "[LOG]"),
    (99.20, "'Cause you like it better when there's none left",            WHITE, "[LOG]"),
    (103.21,"When I'm not in your bed, only time you want me there",       WHITE, "[LOG]"),
    (109.22,"But I want you so bad",                                       WHITE, "[LOG]"),
    (111.50,"Wanna give you everything that I have",                       WHITE, "[LOG]"),
    (115.10,"This is how you should love me, yeah",                        PINK,  "[♡]"),

    # ── Chorus 2 ──────────────────────────────────────────────────────────────
    (121.00,"I'm obsessed, you're not sure",                               RED,   "[FATAL]"),
    (127.00,"If I love you less, will you love me more?",                  PINK,  "[♡]"),
    (133.00,"I pull back, you come forward",                               WHITE, "[LOG]"),
    (139.00,"If I love you less, will you love me more?",                  PINK,  "[♡]"),

    # ── Interlude / Bridge ────────────────────────────────────────────────────
    (145.00,"(Ooh-ooh)",                                                   DIM,   "[OOH]"),
    (149.00,"(Ooh-ooh)",                                                   DIM,   "[OOH]"),
    (153.00,"(Ooh-ooh)",                                                   DIM,   "[OOH]"),

    # ── Outro verse ───────────────────────────────────────────────────────────
    (158.00,"When I'm ready, you're not ready",                            PINK,  "[♡]"),
    (164.00,"Tryna carry this love and it's heavy, yeah",                  PINK,  "[♡]"),

    # ── Outro chorus ──────────────────────────────────────────────────────────
    (170.00,"I'm obsessed, you're not sure",                               RED,   "[FATAL]"),
    (176.00,"If I love you less, will you love me more?",                  PINK,  "[♡]"),
    (182.00,"I pull back, you come forward",                               WHITE, "[LOG]"),
    (188.00,"If I love you less, will you love me more?",                  PINK,  "[♡]"),

    # ── Fade out (3:08 – 3:21) ────────────────────────────────────────────────
    (188.50,"(Ooh-ooh-ooh)",                                               DIM,   "[OOH]"),
    (191.50,"If I love you less, will you love me more?",                  DIM,   "[OOH]"),
    (194.50,"(Ooh-ooh)",                                                   DIM,   "[OOH]"),
    (197.50,"If I love you less, will you love me more?",                  DIM,   "[OOH]"),
    (200.00,"",                                                            WHITE, ""),
    (201.00,"[EOF] Stream terminated — 143 SIGTERM",                       DIM,   ""),
]


def clear():
    print("\033[H\033[J", end="")


def print_line(text, color, prefix):
    if text == "":
        print()
        return
    if prefix:
        print(f"{color}{prefix} {text}{RESET}")
    else:
        print(f"{color}{text}{RESET}")


def play_music(filepath):
    if not PYGAME_OK:
        print(f"{RED}[ERROR] pygame no instalado. Ejecuta: pip install pygame{RESET}")
        return False
    if not os.path.exists(filepath):
        print(f"{RED}[ERROR] Archivo no encontrado: {filepath}{RESET}")
        return False
    pygame.mixer.init()
    pygame.mixer.music.load(filepath)
    pygame.mixer.music.set_volume(0.85)
    pygame.mixer.music.play()
    return True


def stop_music():
    if PYGAME_OK and pygame.mixer.get_init():
        pygame.mixer.music.stop()
        pygame.mixer.quit()


def now_sec(music_playing, start_wall):
    """Devuelve tiempo actual en segundos — desde el audio si está activo."""
    if music_playing:
        pos = pygame.mixer.music.get_pos()
        return pos / 1000.0 if pos >= 0 else time.time() - start_wall
    return time.time() - start_wall


def main():
    audio_file = sys.argv[1] if len(sys.argv) > 1 else "LoveYouLess.mp3"

    clear()
    print(f"{GREEN}{BOLD}[ >>> ЗАПУСК <<< ]{RESET}")
    print(f"{DIM}INITIALIZING EMOTIONAL_CORE_v4.0...{RESET}\n")
    time.sleep(0.8)

    music_playing = play_music(audio_file)

    if not music_playing:
        print(f"{YELLOW}[WARN] Corriendo sin audio — usando reloj del sistema.{RESET}\n")
        time.sleep(1)

    start_wall = time.time()
    idx = 0

    try:
        while idx < len(LYRICS):
            target, text, color, prefix = LYRICS[idx]
            current = now_sec(music_playing, start_wall)

            if current >= target:
                print_line(text, color, prefix)
                idx += 1
            else:
                # Espera precisa: duerme en pasos pequeños para no pasarse
                remaining = target - current
                time.sleep(min(remaining * 0.9, 0.02))

        # Esperar a que la música termine naturalmente
        if music_playing:
            while pygame.mixer.music.get_busy():
                time.sleep(0.3)

    except KeyboardInterrupt:
        pass
    finally:
        stop_music()
        print(f"\n{DIM}Session ended.{RESET}\n")


if __name__ == "__main__":
    main()