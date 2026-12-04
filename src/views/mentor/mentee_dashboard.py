import flet as ft
from services.api_client import ApiClient
from components import theme as T, ui as U


def mentee_dashboard_view(page: ft.Page, api_client: ApiClient, mentor_id, on_back, theme_mode=ft.ThemeMode.LIGHT):
    """Mentor dashboard: track mentee progress, review submissions, manage sessions."""
    p = T.get_palette(theme_mode)
    mentees = api_client.get_active_mentees(mentor_id)

    cards = ft.Column(spacing=T.SPACE_16)
    for m in mentees:
        submissions = api_client.get_mentee_exercise_submissions(m["mentee_id"])

        sub_rows = ft.Column(spacing=T.SPACE_8)
        for s in submissions:
            sub_rows.controls.append(
                ft.Row(
                    [
                        ft.Icon(ft.Icons.ASSIGNMENT, size=T.TEXT_SM, color=p["outline"]),
                        ft.Text(s["title"], weight=ft.FontWeight.W_500, size=T.TEXT_XS, color=p["base"]),
                        ft.Container(expand=True),
                        ft.Text(s["status"], size=T.TEXT_XS, color=p["muted"]),
                        U.primary_button("Feedback", on_click=lambda _: U.toast(page, "Feedback saved.", ok=True), width=70, theme_mode=theme_mode),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                )
            )

        cards.controls.append(
            U.studio_panel(
                [
                    ft.Row([
                        ft.Icon(ft.Icons.PERSON, color=p["seed"], size=T.TEXT_SM),
                        ft.Column([
                            ft.Text(m["mentee_name"], weight=ft.FontWeight.BOLD, size=T.TEXT_XS, color=p["base"]),
                            ft.Text(f"Weak: {', '.join(m['weak_topics'])}", size=T.TEXT_XS, color=p["muted"]),
                            ft.Text(f"Last: {m['last_interaction']}", size=T.TEXT_XS, color=p["muted"]),
                        ], spacing=2),
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    ft.Text("Exercise Submissions", size=T.TEXT_XS, weight=ft.FontWeight.W_700),
                    sub_rows,
                ]
            )
        )

    return ft.Container(
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda _: on_back()),
                        ft.Text("My Mentees", size=T.TEXT_XL, weight=ft.FontWeight.W_700, color=p["base"]),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Divider(height=T.SPACE_16, color=p["outline"]),
                ft.Text(
                    "Track mentee progress and review exercise submissions.",
                    size=T.TEXT_XS,
                    color=p["muted"],
                ),
                cards,
            ],
            spacing=T.SPACE_24,
            scroll=ft.ScrollMode.AUTO,
            expand=True,
        ),
        padding=T.SPACE_32,
        expand=True,
    )
