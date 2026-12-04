import flet as ft
from services.api_client import ApiClient
from components import theme as T, ui as U


def skill_profile_view(page: ft.Page, api_client: ApiClient, user_id, on_back, on_find_mentors, theme_mode=ft.ThemeMode.LIGHT):
    profile = api_client.get_skill_profile(user_id)
    p = T.get_palette(theme_mode)

    def skill_item(skill, score):
        color = T.score_color(score, theme_mode)
        label = "Strong" if score >= 70 else "Needs work"
        return ft.Row(
            [
                ft.Text(skill, width=150, size=14, color=p["muted"]),
                ft.Container(
                    content=ft.Text(f"{score}%", size=14, weight=ft.FontWeight.W_700, color=ft.Colors.WHITE),
                    padding=ft.Padding.symmetric(horizontal=6, vertical=2),
                    border_radius=T.RADIUS_SM,
                    bgcolor=color,
                ),
                ft.Text(label, size=12, color=p["muted"]),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        )

    skill_rows = ft.Column(spacing=15)
    for skill, score in profile["scores"].items():
        skill_rows.controls.append(skill_item(skill, score))

    return ft.Container(
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda _: on_back()),
                        ft.Text("Skill-Gap Profile", size=24, weight=ft.FontWeight.BOLD, color=p["base"]),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Divider(height=T.SPACE_16, color=p["outline"]),
                ft.Column([ft.Text("Your Topic Performance", size=T.TEXT_SM, weight=ft.FontWeight.W_600, color=p["muted"])], spacing=T.SPACE_8),
                skill_rows,
                U.primary_button("Find Mentors for Weak Topics", on_click=lambda _: on_find_mentors(), width=280, theme_mode=theme_mode),
            ],
            spacing=20,
            scroll=ft.ScrollMode.AUTO,
        ),
        padding=T.SPACE_32,
        expand=True,
    )
