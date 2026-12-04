import flet as ft
from services.api_client import ApiClient
from components import theme as T, ui as U


def diagnostic_view(page: ft.Page, api_client: ApiClient, on_back, on_submit, theme_mode=ft.ThemeMode.LIGHT):
    diagnostics = api_client.get_diagnostics()
    p = T.get_palette(theme_mode)

    questions = ft.Column(spacing=18)
    for q in diagnostics["questions"]:
        questions.controls.append(ft.Text(q["text"], weight=ft.FontWeight.BOLD, color=p["base"]))
        if q["type"] == "multiple_choice":
            questions.controls.append(
                ft.RadioGroup(
                    content=ft.Column(
                        [
                            ft.Radio(value="a", label="Option A", label_style=ft.TextStyle(color=p["base"])),
                            ft.Radio(value="b", label="Option B", label_style=ft.TextStyle(color=p["base"])),
                        ],
                        spacing=4,
                    )
                )
            )
        else:
            questions.controls.append(ft.TextField(label="Enter code", multiline=True, border_radius=T.RADIUS_MD))

    def submit_diagnostic(e):
        U.toast(page, "Diagnostic Submitted!", ok=True)
        on_submit()

    return ft.Container(
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda _: on_back()),
                        ft.Text("Diagnostic Assessment", size=24, weight=ft.FontWeight.BOLD, color=p["base"]),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Divider(height=T.SPACE_16, color=p["outline"]),
                questions,
                U.primary_button("Submit Diagnostic", on_click=submit_diagnostic, width=280, theme_mode=theme_mode),
            ],
            spacing=24,
            scroll=ft.ScrollMode.AUTO,
        ),
        padding=T.SPACE_32,
        expand=True,
    )
