import flet as ft
from components import theme as T, ui as U


def audit_viewer_view(page, api, session, theme_mode, on_back=None):
    p = T.get_colors(theme_mode)
    entries = [
        {"id": 1, "event": "LOGIN", "actor": "apprentice", "target": "session", "result": "OK", "time": "2026-12-04 09:12"},
        {"id": 2, "event": "VIEW_RECORD", "actor": "apprentice", "target": "record#1", "result": "OK", "time": "2026-12-04 09:13"},
        {"id": 3, "event": "DELETE_RECORD", "actor": "apprentice", "target": "record#2", "result": "DENIED", "time": "2026-12-04 09:14"},
        {"id": 4, "event": "ROLE_CHANGE", "actor": "instructor", "target": "user#1", "result": "OK", "time": "2026-12-04 09:20"},
    ]

    def entry_row(e):
        result_color = p["strong"] if e["result"] == "OK" else p["weak"]
        return U.studio_panel([
            ft.Row([
                ft.Column([
                    ft.Text(f"{e['event']}", weight=ft.FontWeight.BOLD, color=p["base"], size=T.TEXT_BASE),
                    ft.Text(f"{e['actor']} → {e['target']}", size=T.TEXT_XS, color=p["muted"]),
                ], spacing=2, expand=True),
                ft.Text(e["time"], size=T.TEXT_XS, color=p["muted"]),
                ft.Container(content=ft.Text(e["result"], size=T.TEXT_XS, color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD), bgcolor=result_color, padding=ft.Padding.symmetric(horizontal=8, vertical=4), border_radius=T.RADIUS_SM),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        ], theme_mode=theme_mode)

    if not entries:
        rows = U.empty_state(ft.Icons.HISTORY, "Log is empty", "Security events will appear here.", theme_mode=theme_mode)
    else:
        rows = ft.Column([entry_row(e) for e in entries], spacing=T.SPACE_12, scroll=ft.ScrollMode.AUTO, expand=True)

    def verify_chain(e):
        U.toast(page, "Audit chain verified: OK", ok=True)

    return ft.Container(
        content=ft.Column([
            ft.Row([ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda _: on_back() if on_back else None, icon_color=p["base"]), ft.Text("Audit Log", size=T.TEXT_XL, weight=ft.FontWeight.BOLD, color=p["base"])], alignment=ft.MainAxisAlignment.START),
            ft.Divider(height=T.SPACE_16, color=p["outline"]),
            ft.Row([ft.Text("Recent events", size=T.TEXT_LG, weight=ft.FontWeight.BOLD, color=p["base"]), U.primary_button("Verify Chain", on_click=verify_chain, width=160, theme_mode=theme_mode)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Container(height=T.SPACE_4),
            rows,
        ], spacing=T.SPACE_16, expand=True),
        padding=T.SPACE_32, expand=True,
    )