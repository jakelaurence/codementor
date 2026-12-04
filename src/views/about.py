import flet as ft
from components import theme as T, ui as U
import app_info


def about_view(page, theme_mode, on_back=None):
    p = T.get_colors(theme_mode)
    return ft.Container(
        content=ft.Column([
            ft.Row([ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda _: on_back() if on_back else None, icon_color=p["base"]), ft.Text("About", size=T.TEXT_XL, weight=ft.FontWeight.BOLD, color=p["base"])], alignment=ft.MainAxisAlignment.START),
            ft.Divider(height=T.SPACE_16, color=p["outline"]),
            U.studio_panel([
                ft.Row([
                    ft.Icon(ft.Icons.CODE, size=48, color=p["accent"]),
                    ft.Column([
                        ft.Text(app_info.APP_NAME, size=T.TEXT_XXL, weight=ft.FontWeight.BOLD, color=p["base"]),
                        ft.Text(app_info.APP_DESCRIPTION, size=T.TEXT_SM, color=p["muted"]),
                        ft.Text(f"Version {app_info.APP_VERSION}", size=T.TEXT_XS, color=p["muted"]),
                    ], spacing=4),
                ], spacing=T.SPACE_16, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                ft.Divider(height=T.SPACE_12, color=p["outline"]),
                ft.Text("Combined project: CCCS 106 + CS 319 (IAS Track A)", size=T.TEXT_SM, color=p["muted"]),
                ft.Text("Built with Flet 0.86.5", size=T.TEXT_XS, color=p["muted"]),
            ], theme_mode=theme_mode),
        ], spacing=T.SPACE_16, expand=True),
        padding=T.SPACE_32, expand=True,
    )