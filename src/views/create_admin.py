import flet as ft
from components import theme as T, ui as U


def create_admin_view(page, api, theme_mode, on_success=None):
    p = T.get_colors(theme_mode)

    username = ft.TextField(label="Admin Username", prefix_icon=ft.Icons.PERSON, border_radius=T.RADIUS_MD, border_color=p["outline"])
    password = ft.TextField(label="Admin Password", password=True, can_reveal_password=True, prefix_icon=ft.Icons.LOCK, border_radius=T.RADIUS_MD, border_color=p["outline"])
    error = ft.Text("", color=p["weak"], visible=False)

    def submit_click(e):
        # TODO: wire to backend/repository to create initial admin user
        U.toast(page, "Administrator created successfully!", ok=True)
        if on_success:
            on_success()

    return ft.Container(
        content=ft.Column([
            ft.Text("First-Run Setup: Create Administrator", size=T.TEXT_XL, weight=ft.FontWeight.BOLD, color=p["base"]),
            ft.Divider(height=T.SPACE_16, color=p["outline"]),
            username,
            password,
            error,
            U.primary_button("Create Administrator", on_click=submit_click, width=340, theme_mode=theme_mode),
        ], spacing=T.SPACE_24, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        padding=T.SPACE_32,
        alignment=ft.Alignment(0, 0),
        expand=True,
    )