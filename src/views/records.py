import flet as ft
from components import theme as T, ui as U


def records_view(page, api, session, theme_mode, on_back=None):
    p = T.get_colors(theme_mode)
    records = [
        {"id": 1, "title": "OOP Basics", "topic": "OOP", "status": "Submitted"},
        {"id": 2, "title": "Array Filtering", "topic": "arrays", "status": "Draft"},
        {"id": 3, "title": "Recursion Practice", "topic": "control structures", "status": "Graded"},
    ]

    search = ft.TextField(label="Search records", prefix_icon=ft.Icons.SEARCH, border_radius=T.RADIUS_MD, border_color=p["outline"], expand=True)
    topic_filter = ft.Dropdown(label="Topic", options=[ft.dropdown.Option("All"), ft.dropdown.Option("OOP"), ft.dropdown.Option("arrays"), ft.dropdown.Option("control structures")], value="All", border_radius=T.RADIUS_MD)

    def delete_record(record_id):
        def confirm_delete(e):
            U.toast(page, "Record deleted (mock)", ok=True)
            dialog.open = False
            page.update()

        dialog = ft.AlertDialog(
            title=ft.Text("Confirm Deletion"),
            content=ft.Text("Are you sure you want to delete this record? This action cannot be undone."),
            actions=[
                ft.TextButton("Cancel", on_click=lambda e: setattr(dialog, "open", False) or page.update()),
                ft.TextButton("Delete", on_click=confirm_delete, style=ft.ButtonStyle(color=p["weak"])),
            ],
        )
        page.dialog = dialog
        dialog.open = True
        page.update()

    def record_row(r):
        status_color = p["strong"] if r["status"] == "Graded" else (p["accent"] if r["status"] == "Submitted" else p["muted"])
        return U.studio_panel([
            ft.Row([
                ft.Column([
                    ft.Text(r["title"], weight=ft.FontWeight.BOLD, color=p["base"], size=T.TEXT_BASE),
                    ft.Text(f"Topic: {r['topic']}", size=T.TEXT_XS, color=p["muted"]),
                ], spacing=2, expand=True),
                ft.Container(content=ft.Text(r["status"], size=T.TEXT_XS, color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD), bgcolor=status_color, padding=ft.Padding.symmetric(horizontal=8, vertical=4), border_radius=T.RADIUS_SM),
                ft.IconButton(ft.Icons.EDIT, icon_color=p["accent"], tooltip="Edit"),
                ft.IconButton(ft.Icons.DELETE, icon_color=p["weak"], tooltip="Delete", on_click=lambda _: delete_record(r["id"])),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        ], theme_mode=theme_mode)

    if not records:
        rows = U.empty_state(ft.Icons.INBOX_OUTLINED, "No records yet", "Create your first record to get started.", theme_mode=theme_mode)
    else:
        rows = ft.Column([record_row(r) for r in records], spacing=T.SPACE_12, scroll=ft.ScrollMode.AUTO, expand=True)

    def add_record(e):
        U.toast(page, "Add record (not yet wired to backend)", ok=True)

    return ft.Container(
        content=ft.Column([
            ft.Row([ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda _: on_back() if on_back else None, icon_color=p["base"]), ft.Text("Records", size=T.TEXT_XL, weight=ft.FontWeight.BOLD, color=p["base"])], alignment=ft.MainAxisAlignment.START),
            ft.Divider(height=T.SPACE_16, color=p["outline"]),
            ft.Row([search, topic_filter, U.primary_button("New Record", on_click=add_record, width=160, theme_mode=theme_mode)], spacing=T.SPACE_12, vertical_alignment=ft.CrossAxisAlignment.END),
            ft.Container(height=T.SPACE_8),
            rows,
        ], spacing=T.SPACE_16, expand=True),
        padding=T.SPACE_32, expand=True,
    )