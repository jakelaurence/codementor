import flet as ft
from components import theme as T, ui as U


def admin_view(page, api, session, theme_mode, on_back=None):
    p = T.get_colors(theme_mode)
    users = [
        {"id": 1, "username": "apprentice", "role": "apprentice", "active": True},
        {"id": 2, "username": "mentor", "role": "mentor", "active": True},
        {"id": 3, "username": "admin", "role": "admin", "active": True},
    ]

    def user_row(u):
        role_color = p["accent"] if u["role"] == "admin" else (p["strong"] if u["role"] == "mentor" else p["muted"])
        status = "Active" if u["active"] else "Disabled"
        status_color = p["strong"] if u["active"] else p["weak"]
        return U.studio_panel([
            ft.Row([
                ft.CircleAvatar(content=ft.Text(u["username"][:2].upper(), size=T.TEXT_SM, color=ft.Colors.WHITE), radius=18, bgcolor=role_color),
                ft.Column([
                    ft.Text(u["username"], weight=ft.FontWeight.BOLD, color=p["base"], size=T.TEXT_BASE),
                    ft.Text(f"ID {u['id']}", size=T.TEXT_XS, color=p["muted"]),
                ], spacing=2, expand=True),
                ft.Container(content=ft.Text(u["role"].title(), size=T.TEXT_XS, color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD), bgcolor=role_color, padding=ft.Padding.symmetric(horizontal=8, vertical=4), border_radius=T.RADIUS_SM),
                ft.Container(content=ft.Text(status, size=T.TEXT_XS, color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD), bgcolor=status_color, padding=ft.Padding.symmetric(horizontal=8, vertical=4), border_radius=T.RADIUS_SM),
                ft.IconButton(ft.Icons.EDIT, icon_color=p["accent"], tooltip="Edit role"),
                ft.IconButton(ft.Icons.BLOCK, icon_color=p["weak"], tooltip="Disable"),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        ], theme_mode=theme_mode)

    rows = ft.Column([user_row(u) for u in users], spacing=T.SPACE_12, scroll=ft.ScrollMode.AUTO, expand=True)

    def create_admin(e):
        U.toast(page, "Create administrator (first-run flow) — not yet wired", ok=True)

    return ft.Container(
        content=ft.Column([
            ft.Row([ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda _: on_back() if on_back else None, icon_color=p["base"]), ft.Text("Admin", size=T.TEXT_XL, weight=ft.FontWeight.BOLD, color=p["base"])], alignment=ft.MainAxisAlignment.START),
            ft.Divider(height=T.SPACE_16, color=p["outline"]),
            ft.Row([ft.Text("Users & Roles", size=T.TEXT_LG, weight=ft.FontWeight.BOLD, color=p["base"]), U.primary_button("Create Administrator", on_click=create_admin, width=200, theme_mode=theme_mode)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Container(height=T.SPACE_4),
            rows,
        ], spacing=T.SPACE_16, expand=True),
        padding=T.SPACE_32, expand=True,
    )