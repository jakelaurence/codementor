import flet as ft
from services.api_client import ApiClient
from components import theme as T, ui as U


def register_view(page: ft.Page, api_client: ApiClient, theme_mode=ft.ThemeMode.LIGHT, on_success=None, on_back=None):
    """Sign up view with role selection."""
    p = T.get_colors(theme_mode)
    username = ft.TextField(label="Username", prefix_icon=ft.Icons.PERSON_OUTLINE, border_radius=T.RADIUS_MD, border_color=p["outline"])
    password = ft.TextField(label="Password", password=True, can_reveal_password=True, prefix_icon=ft.Icons.LOCK_OUTLINE, border_radius=T.RADIUS_MD, border_color=p["outline"])
    role_dropdown = ft.Dropdown(
        label="I am a...",
        options=[
            ft.dropdown.Option("apprentice", "Apprentice (Student)"),
            ft.dropdown.Option("mentor", "Mentor (Peer Teacher)"),
        ],
        value="apprentice",
        border_color=p["outline"],
    )
    error = ft.Text("", color=p["weak"], visible=False)

    def signup_click(e):
        if not username.value or not password.value:
            error.value = "Please fill in all fields."
            error.visible = True
            page.update()
            return

        user = api_client.register(username.value, password.value, role_dropdown.value)
        if "role" in user:
            U.toast(page, "Account created! Please sign in.", ok=True)
            on_success()
        else:
            error.value = "Registration failed."
            error.visible = True
            page.update()

    return ft.Container(
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda _: on_back() if on_back else None),
                        ft.Text("Create Account", size=T.TEXT_XL, weight=ft.FontWeight.BOLD, color=p["base"]),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Divider(height=T.SPACE_16, color=p["outline"]),
                ft.Text("Join the CodeMentor community.", size=T.TEXT_SM, color=p["muted"]),
                ft.Container(height=10),
                username,
                password,
                role_dropdown,
                error,
                U.primary_button("Create Account", on_click=signup_click, width=340, theme_mode=theme_mode),
            ],
            spacing=T.SPACE_24,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        alignment=ft.Alignment(0, 0),
        padding=T.SPACE_32,
        expand=True,
    )
