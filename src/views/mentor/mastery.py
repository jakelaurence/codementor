import flet as ft
from services.api_client import ApiClient
from components import theme as T, ui as U


def mastery_view(page: ft.Page, api_client: ApiClient, user_id, on_back, theme_mode=ft.ThemeMode.LIGHT):
    """Topic mastery verification (≥ 80% per topic) & availability setup for mentors."""
    profile = api_client.get_mentor_profile(user_id)
    p = T.get_palette(theme_mode)

    mastery_rows = ft.Column(spacing=T.SPACE_16)
    for topic, score in profile["mastery"].items():
        color = p["strong"] if score >= 80 else p["weak"]
        label = "Verified" if score >= 80 else "Below threshold"
        mastery_rows.controls.append(
            ft.Row(
                [
                    ft.Text(topic, size=14, weight=ft.FontWeight.W_500, width=150, color=p["base"]),
                    ft.Container(expand=True),
                    ft.Text(f"{score}%", size=14, weight=ft.FontWeight.W_700, color=color),
                    ft.Container(
                        content=ft.Text(label, size=10, color=ft.Colors.WHITE),
                        padding=ft.Padding.symmetric(horizontal=8, vertical=2),
                        border_radius=T.RADIUS_SM,
                        bgcolor=color,
                    ),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            )
        )
        mastery_rows.controls.append(
            ft.ProgressBar(
                value=score / 100,
                color=color,
                bgcolor=p["surface_tint"],
                bar_height=5,
                border_radius=T.RADIUS_SM,
            )
        )

    availability_section = ft.Column(spacing=T.SPACE_16)
    for date, slots in profile["availability"].items():
        slots_text = ", ".join(slots)
        availability_section.controls.append(
            U.studio_panel([
                ft.Row([
                    ft.Text(date, width=120, weight=ft.FontWeight.W_500, color=p["muted"]),
                    ft.Container(expand=True),
                    ft.Text(slots_text, color=p["muted"]),
                    U.studio_button("Edit", lambda e: U.toast(page, "Availability updated.", ok=True), theme_mode=theme_mode),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ], theme_mode=theme_mode)
        )

    return ft.Container(
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda _: on_back()),
                        ft.Text("Topic Mastery & Availability", size=T.TEXT_XL, weight=ft.FontWeight.W_700, color=p["base"]),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Divider(height=T.SPACE_16, color=p["outline"]),
                ft.Text("Mastery Verification", size=18, weight=ft.FontWeight.W_600, color=p["base"]),
                ft.Text(
                    "Topics with ≥ 80% mastery qualify you to mentor apprentices in that topic.",
                    size=13,
                    color=p["muted"],
                ),
                mastery_rows,
                ft.Divider(height=T.SPACE_32),
                ft.Text("Availability Schedule", size=18, weight=ft.FontWeight.W_600, color=p["base"]),
                ft.Text(
                    "Set when you are available to be paired with apprentices.",
                    size=13,
                    color=p["muted"],
                ),
                availability_section,
                U.primary_button(
                    "Save Mastery & Availability",
                    on_click=lambda _: U.toast(page, "Saved successfully.", ok=True),
                    width=260,
                    theme_mode=theme_mode,
                ),
            ],
            spacing=T.SPACE_24,
            scroll=ft.ScrollMode.AUTO,
        ),
        padding=T.SPACE_32,
        expand=True,
    )
