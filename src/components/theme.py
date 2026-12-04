"""Studio Design Tokens.

Design Direction: Sleek, high-end developer studio workspace.
Deep slate darks, vibrant sharp accents, and clean card-based layout.
"""
import flet as ft

# Palette — Studio
LIGHT = {
    "bg": "#f9f9f9",
    "surface": "#ffffff",
    "outline": "#e0e0e0",
    "base": "#1a1a1a",
    "muted": "#757575",
    "accent": "#d97706", # Rich amber
    "strong": "#059669", # Emerald
    "weak": "#dc2626",   # Crimson
    "seed": "#059669",
    "seed_dark": "#1a1a1a",
}

DARK = {
    "bg": "#0f1117",     # Deep slate background
    "surface": "#1e2330", # Frosted surface
    "outline": "#2d3446", # Subtle border
    "base": "#f8fafc",    # Off-white ink
    "muted": "#94a3b8",   # Soft cool grey
    "accent": "#fbbf24",  # Glowing amber
    "strong": "#10b981",  # Vibrant emerald
    "weak": "#f87171",    # Soft crimson
    "seed": "#10b981",
    "seed_dark": "#f8fafc",
}

def get_colors(theme_mode=ft.ThemeMode.LIGHT) -> dict:
    return DARK if theme_mode == ft.ThemeMode.DARK else LIGHT


def get_palette(theme_mode=ft.ThemeMode.LIGHT) -> dict:
    return get_colors(theme_mode)

def score_color(score, theme_mode=ft.ThemeMode.LIGHT) -> str:
    p = get_colors(theme_mode)
    if score >= 70:
        return p["strong"]
    if score >= 50:
        return p["accent"]
    return p["weak"]

def build_light_theme() -> ft.Theme:
    theme = ft.Theme(color_scheme_seed="#059669", use_material3=True)
    theme.page_background = LIGHT["bg"]
    return theme

def build_dark_theme() -> ft.Theme:
    theme = ft.Theme(color_scheme_seed="#10b981", use_material3=True)
    theme.page_background = DARK["bg"]
    return theme

# Typography Scale
TEXT_XS = 11
TEXT_SM = 13
TEXT_BASE = 15
TEXT_LG = 17
TEXT_XL = 22
TEXT_XXL = 28

# Spacing
SPACE_4 = 4
SPACE_8 = 8
SPACE_12 = 12
SPACE_16 = 16
SPACE_24 = 24
SPACE_32 = 32

# Radius
RADIUS_SM = 4
RADIUS_MD = 8
RADIUS_LG = 16
