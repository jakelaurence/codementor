import flet as ft
from components import theme as T


def palette(theme_mode=ft.ThemeMode.LIGHT) -> dict:
    return T.get_colors(theme_mode)


def studio_button(text, on_click, icon=None, variant="primary", theme_mode=ft.ThemeMode.LIGHT):
    """Warm, editorial button with subtle ink feedback and hover lift."""
    p = palette(theme_mode)
    is_primary = variant == "primary"
    base_bg = p["accent"] if is_primary else ft.Colors.TRANSPARENT
    hover_bg = p["seed_dark"] if is_primary else p["surface"]

    container = ft.Container(
        content=ft.Row([ft.Icon(icon, size=16, color=ft.Colors.WHITE if is_primary else p["base"]), ft.Text(text, weight=ft.FontWeight.W_700, color=ft.Colors.WHITE if is_primary else p["base"])], alignment=ft.MainAxisAlignment.CENTER),
        on_click=on_click,
        padding=ft.Padding.symmetric(horizontal=T.SPACE_16, vertical=T.SPACE_8),
        bgcolor=base_bg,
        border=ft.Border.all(1.5, p["outline"]),
        border_radius=T.RADIUS_SM,
        animate=ft.Animation(150, ft.AnimationCurve.EASE_OUT),
        scale=ft.Scale(1.0),
        animate_scale=ft.Animation(150, ft.AnimationCurve.EASE_OUT),
    )

    def on_hover(e):
        if e.data == "true":
            container.bgcolor = hover_bg
            container.scale = ft.Scale(1.04)
        else:
            container.bgcolor = base_bg
            container.scale = ft.Scale(1.0)
        container.update()

    container.on_hover = on_hover
    return container


def studio_panel(controls, title=None, theme_mode=ft.ThemeMode.LIGHT):
    """Warm editorial panel with paper texture feel — solid borders, no drop shadows."""
    p = palette(theme_mode)

    # Force wrap into a list if it's not already a list
    if not isinstance(controls, list):
        controls = [controls]

    items = []
    if title:
        items.append(ft.Text(title, size=T.TEXT_LG, weight=ft.FontWeight.W_900, color=p["muted"]))
        items.append(ft.Divider(height=T.SPACE_12, color=p["outline"]))
    items.extend(controls)

    return ft.Container(
        content=ft.Column(items),
        bgcolor=p["surface"],
        border=ft.Border.all(1.5, p["outline"]),
        border_radius=T.RADIUS_MD,
        padding=T.SPACE_24,
    )


def section_label(text, theme_mode=ft.ThemeMode.LIGHT):
    """Label for section headers in forms/lists."""
    return ft.Text(text, size=T.TEXT_SM, weight=ft.FontWeight.W_600, color=palette(theme_mode)["muted"])


def primary_button(text, on_click, width=320, theme_mode=ft.ThemeMode.LIGHT):
    """Primary call-to-action button."""
    return ft.ElevatedButton(
        text,
        on_click=on_click,
        style=ft.ButtonStyle(
            bgcolor=palette(theme_mode)["accent"],
            color=ft.Colors.WHITE,
            padding=ft.Padding.symmetric(vertical=T.SPACE_12),
            shape=ft.RoundedRectangleBorder(radius=T.RADIUS_MD),
        ),
        width=width,
    )


def empty_state(icon, title, subtitle, theme_mode=ft.ThemeMode.LIGHT):
    """Friendly empty state for lists."""
    return ft.Container(
        content=ft.Column(
            [
                ft.Icon(icon, size=32, color=palette(theme_mode)["outline"]),
                ft.Text(title, size=14, color=palette(theme_mode)["muted"], weight=ft.FontWeight.W_600),
                ft.Text(subtitle, size=12, color=palette(theme_mode)["weak"]),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=6,
        ),
        padding=32,
        alignment=ft.Alignment(0, 0),
    )


def toast(page, message, ok):
    """Toast notification helper."""
    p = T.get_colors()
    color = p["strong"] if ok else p["weak"]
    snack = ft.SnackBar(
        content=ft.Text(message, color=color),
        duration=2000,
        bgcolor=p["surface"],
    )
    page.overlay.append(snack)
    snack.open = True
    page.update()
