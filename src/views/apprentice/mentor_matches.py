import flet as ft
from services.api_client import ApiClient
from components import theme as T, ui as U


def mentor_matches_view(page: ft.Page, api_client: ApiClient, theme_mode=ft.ThemeMode.LIGHT, on_back=None):
    weak_topics = ["OOP", "arrays"]
    mentors = api_client.get_mentor_rankings(weak_topics)
    p = T.get_palette(theme_mode)

    eligible_mentors = [
        m for m in mentors
        if all(m["mastery"].get(topic, 0) >= 80 for topic in weak_topics)
    ]

    def handle_request(mentor_id):
        result = api_client.send_pairing_request(mentor_id)
        if result["success"]:
            U.toast(page, result["message"], ok=True)
        else:
            U.toast(page, result["message"], ok=False)

    def mentor_card(m):
        breakdown = ", ".join([f"{t}: {v}%" for t, v in m["mastery"].items()])
        badge_color = p["strong"] if m["badge"] == "available" else p["weak"]

        return U.studio_panel([
            ft.Row([
                ft.Row([
                    ft.Icon(ft.Icons.PERSON, color=p["seed"], size=20),
                    ft.Column([
                        ft.Text(m["name"], weight=ft.FontWeight.BOLD, color=p["base"]),
                        ft.Text(f"Match Score: {m['match_score']}%", size=T.TEXT_XS, color=p["muted"]),
                    ], spacing=2),
                ]),
                ft.Container(expand=True),
                ft.Container(
                    content=ft.Text(m["availability"].upper(), size=T.TEXT_XS, weight=ft.FontWeight.W_700, color=badge_color),
                    padding=ft.Padding.symmetric(horizontal=8, vertical=2),
                    border_radius=T.RADIUS_SM,
                    bgcolor=badge_color,
                ),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Divider(height=T.SPACE_16, color=p["outline"]),
            ft.Text(breakdown, size=T.TEXT_XS, color=p["muted"]),
            U.studio_button("Send Pairing Request", lambda e, mid=m["id"]: handle_request(mid), icon=ft.Icons.SEND, variant="primary", theme_mode=theme_mode),
        ])

    match_rows = ft.Column(spacing=T.SPACE_16)

    for mentor in eligible_mentors:
        match_rows.controls.append(mentor_card(mentor))

    return ft.Container(
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda _: on_back() if on_back else None),
                        ft.Text("Ranked Mentor Matches", size=T.TEXT_XL, weight=ft.FontWeight.BOLD, color=p["base"]),
                    ],
                    alignment=ft.MainAxisAlignment.START,
                ),
                ft.Divider(height=T.SPACE_16, color=p["outline"]),
                ft.Text("Top mentors for your weak topics", size=20, weight=ft.FontWeight.BOLD, color=p["base"]),
                match_rows,
            ],
            spacing=T.SPACE_24,
            scroll=ft.ScrollMode.AUTO,
        ),
        padding=T.SPACE_32,
        expand=True,
    )
