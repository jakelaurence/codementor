import flet as ft
from components import theme as T, ui as U


def settings_view(page: ft.Page, theme_mode=ft.ThemeMode.LIGHT, session=None, on_back=None):
    p = T.get_colors(theme_mode)
    session = session or {}

    avatar_display = ft.CircleAvatar(
        content=ft.Text(session.get("username", "U")[:2].upper(), size=T.TEXT_LG, color=ft.Colors.WHITE),
        radius=32,
        bgcolor=p["accent"],
    )

    notifications_switch = ft.Switch(value=True, label="Enable Notifications")
    compact_mode_switch = ft.Switch(value=False, label="Compact Density")

    avatar_row = ft.Row(
        [
            ft.Column(
                [
                    avatar_display,
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=T.SPACE_8,
            ),
            ft.Column(
                [
                    ft.Text(session.get("username", "Apprentice"), weight=ft.FontWeight.BOLD, color=p["base"], size=T.TEXT_BASE),
                    ft.Text(str(session.get("role") or "apprentice").title(), size=T.TEXT_XS, color=p["muted"]),
                    ft.Text(f"ID: {session.get('user_id', '-')}", size=T.TEXT_XS, color=p["muted"]),
                ],
                spacing=T.SPACE_4,
                tight=True,
            ),
        ],
        alignment=ft.MainAxisAlignment.START,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=T.SPACE_24,
    )

    def save_settings(e):
        U.toast(page, "Settings saved successfully!", ok=True)

    return ft.Container(
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda _: on_back() if on_back else None, icon_color=p["base"]),
                        ft.Text("Studio Settings", size=T.TEXT_XL, weight=ft.FontWeight.BOLD, color=p["base"]),
                    ],
                    alignment=ft.MainAxisAlignment.START,
                ),
                ft.Divider(height=T.SPACE_16, color=p["outline"]),
                ft.Column([avatar_row], spacing=T.SPACE_24),
                U.studio_panel([
                    ft.Text("Preferences", size=T.TEXT_LG, weight=ft.FontWeight.BOLD, color=p["base"]),
                    ft.Divider(height=T.SPACE_12, color=p["outline"]),
                    notifications_switch,
                    compact_mode_switch,
                ], theme_mode=theme_mode),
                ft.Container(height=10),
                U.primary_button("Save Changes", on_click=save_settings, width=240, theme_mode=theme_mode),
            ],
            spacing=T.SPACE_24,
            scroll=ft.ScrollMode.AUTO,
        ),
        padding=T.SPACE_32,
        expand=True,
    )

    notifications_switch = ft.Switch(value=True, label="Enable Notifications")
    compact_mode_switch = ft.Switch(value=False, label="Compact Density")

    def pick_avatar(e):
        file_picker.pick_files(
            allow_multiple=False,
            allowed_extensions=["png", "jpg", "jpeg", "gif", "webp"],
        )

    avatar_row = ft.Row(
        [
            ft.Column(
                [
                    avatar_display,
                    ft.ElevatedButton("Change Photo", icon=ft.Icons.IMAGE, on_click=pick_avatar, width=130),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=T.SPACE_8,
            ),
            ft.Column(
                [
                    ft.Text(session.get("username", "Apprentice"), weight=ft.FontWeight.BOLD, color=p["base"], size=T.TEXT_BASE),
                    ft.Text(str(session.get("role") or "apprentice").title(), size=T.TEXT_XS, color=p["muted"]),
                    ft.Text(f"ID: {session.get('user_id', '-')}", size=T.TEXT_XS, color=p["muted"]),
                ],
                spacing=T.SPACE_4,
                tight=True,
            ),
        ],
        alignment=ft.MainAxisAlignment.START,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=T.SPACE_24,
    )

    def save_settings(e):
        U.toast(page, "Settings saved successfully!", ok=True)

    return ft.Container(
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda _: on_back() if on_back else None, icon_color=p["base"]),
                        ft.Text("Studio Settings", size=T.TEXT_XL, weight=ft.FontWeight.BOLD, color=p["base"]),
                    ],
                    alignment=ft.MainAxisAlignment.START,
                ),
                ft.Divider(height=T.SPACE_16, color=p["outline"]),
                ft.Column([avatar_row], spacing=T.SPACE_24),
                U.studio_panel([
                    ft.Text("Preferences", size=T.TEXT_LG, weight=ft.FontWeight.BOLD, color=p["base"]),
                    ft.Divider(height=T.SPACE_12, color=p["outline"]),
                    notifications_switch,
                    compact_mode_switch,
                ], theme_mode=theme_mode),
                ft.Container(height=10),
                U.primary_button("Save Changes", on_click=save_settings, width=240, theme_mode=theme_mode),
            ],
            spacing=T.SPACE_24,
            scroll=ft.ScrollMode.AUTO,
        ),
        padding=T.SPACE_32,
        expand=True,
    )


def help_view(page: ft.Page, theme_mode=ft.ThemeMode.LIGHT, on_back=None):
    p = T.get_colors(theme_mode)

    faq_items = [
        ("How does mentor matching work?", "Our algorithm pairs you with verified mentors (≥80% mastery) based on your weak topics identified during diagnostic assessments."),
        ("How do I request a session?", "Go to 'Ranked Mentor Matches' from your apprentice dashboard and click 'Send Pairing Request' on any available mentor."),
        ("How are mastery levels verified?", "Mentors complete rigorous diagnostic checks and maintain high performance scores across coding topics."),
    ]

    faq_controls = []
    for q, a in faq_items:
        faq_controls.append(
            U.studio_panel([
                ft.Text(q, weight=ft.FontWeight.BOLD, size=T.TEXT_BASE, color=p["base"]),
                ft.Container(height=4),
                ft.Text(a, size=T.TEXT_SM, color=p["muted"]),
            ], theme_mode=theme_mode)
        )

    return ft.Container(
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda _: on_back() if on_back else None, icon_color=p["base"]),
                        ft.Text("Help & Documentation", size=T.TEXT_XL, weight=ft.FontWeight.BOLD, color=p["base"]),
                    ],
                    alignment=ft.MainAxisAlignment.START,
                ),
                ft.Divider(height=T.SPACE_16, color=p["outline"]),
                ft.Text("Frequently Asked Questions", size=T.TEXT_LG, weight=ft.FontWeight.BOLD, color=p["base"]),
                ft.Column(faq_controls, spacing=T.SPACE_16),
                ft.Container(height=10),
                U.studio_panel([
                    ft.Text("Need direct support?", weight=ft.FontWeight.BOLD, color=p["base"]),
                    ft.Text("Contact our developer success team at support@codementor.studio", size=T.TEXT_SM, color=p["muted"]),
                ], theme_mode=theme_mode),
            ],
            spacing=T.SPACE_24,
            scroll=ft.ScrollMode.AUTO,
        ),
        padding=T.SPACE_32,
        expand=True,
    )
