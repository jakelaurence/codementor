import flet as ft
from services.api_client import ApiClient
from components import theme as T, ui as U


def pairing_requests_view(page: ft.Page, api_client: ApiClient, mentor_id, on_back, theme_mode=ft.ThemeMode.LIGHT):
    p = T.get_palette(theme_mode)
    empty_state = U.empty_state(ft.Icons.INBOX, "No pending pairing requests.", "Nothing awaiting your response.", theme_mode=theme_mode)

    rows = ft.Column(spacing=12)

    def _card(req):
        def accept(e):
            res = api_client.accept_pairing_request(req["request_id"])
            U.toast(page, res["message"], ok=True)
            rebuild()
            page.update()

        def decline(e):
            res = api_client.decline_pairing_request(req["request_id"])
            U.toast(page, res["message"], ok=False)
            rebuild()
            page.update()

        return U.studio_panel(ft.Column([
            ft.Row([
                ft.Icon(ft.Icons.PERSON_ADD, color=p["seed"], size=20),
                ft.Text(req["apprentice_name"], weight=ft.FontWeight.BOLD, size=T.TEXT_XS),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Text(f"Topic: {req['topic']}", size=T.TEXT_XS, color=p["muted"]),
            ft.Text(req["message"], size=T.TEXT_XS),
            ft.Divider(height=T.SPACE_16, color=p["outline"]),
            ft.Row(
                [
                    ft.Text(req["created_at"], size=11, color=p["muted"]),
                    ft.Container(expand=True),
                    U.studio_button("Accept", lambda e: accept(e), icon=ft.Icons.CHECK, variant="primary", theme_mode=theme_mode),
                    U.studio_button("Decline", lambda e: decline(e), icon=ft.Icons.CROSS, variant="primary", theme_mode=theme_mode),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
        ]))

    def rebuild():
        rows.controls.clear()
        current = api_client.get_incoming_pairing_requests(mentor_id)
        if not current:
            rows.controls.append(empty_state)
        else:
            for r in current:
                rows.controls.append(_card(r))

    rebuild()

    return ft.Container(
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda _: on_back()),
                        ft.Text("Pairing Requests", size=24, weight=ft.FontWeight.BOLD, color=p["base"]),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Divider(height=T.SPACE_16, color=p["outline"]),
                ft.Text("Incoming Requests", size=18, weight=ft.FontWeight.W_600, color=p["muted"]),
                rows,
            ],
            spacing=20,
            scroll=ft.ScrollMode.AUTO,
        ),
        padding=T.SPACE_32,
        expand=True,
    )
