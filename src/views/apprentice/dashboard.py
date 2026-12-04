import flet as ft
from services.api_client import ApiClient
from components import theme as T, ui as U


def apprentice_dashboard_view(page: ft.Page, api_client: ApiClient, user_id, nav, theme_mode=ft.ThemeMode.LIGHT):
    pairings = api_client.get_active_pairings(user_id)
    exercises = api_client.get_practice_exercises(user_id)
    diagnostics = api_client.get_diagnostics()
    p = T.get_palette(theme_mode)

    # Panel for each pairing
    def pairing_card(pair):
        return U.studio_panel(ft.Column([
            ft.Text(pair["mentor_name"], weight=ft.FontWeight.BOLD, color=p["base"]),
            ft.Text(f"Topic: {pair['topic']}", color=p["muted"]),
            ft.Text(f"Next: {pair['next_session']}", color=p["muted"]),
        ]), theme_mode=theme_mode)

    # Panel for each exercise
    def exercise_card(ex):
        return U.studio_panel(ft.Column([
            ft.Text(ex["title"], weight=ft.FontWeight.BOLD, color=p["base"]),
            ft.Text(f"{ex['topic']} | {ex['difficulty']}", color=p["muted"]),
        ]), theme_mode=theme_mode)

    pair_rows = ft.Column(spacing=T.SPACE_8)
    if not pairings:
        pair_rows.controls.append(
            U.empty_state(ft.Icons.PEOPLE_OUTLINE, "No active pairings", "Find mentors to get started.", theme_mode=theme_mode)
        )
    else:
        for pair in pairings:
            pair_rows.controls.append(pairing_card(pair))

    exercise_rows = ft.Column(spacing=T.SPACE_8)
    for ex in exercises:
        exercise_rows.controls.append(exercise_card(ex))

    # Diagnostic section
    diag_questions = diagnostics.get("questions", []) if isinstance(diagnostics, dict) else []
    diag_panel = U.studio_panel([
        ft.Text("Skill Diagnostic Assessment", size=T.TEXT_BASE, weight=ft.FontWeight.BOLD, color=p["base"]),
        ft.Text(f"{len(diag_questions)} questions available", size=T.TEXT_XS, color=p["muted"]),
        U.primary_button("Start Diagnostic", on_click=lambda _: nav["diagnostic"]() if nav else None, width=200, theme_mode=theme_mode),
    ], theme_mode=theme_mode)

    return ft.Container(
        content=ft.Column(
            [
                ft.Text("Dashboard", size=T.TEXT_XXL, weight=ft.FontWeight.BOLD, color=p["base"]),
                ft.Divider(height=T.SPACE_24, color=p["outline"]),
                diag_panel,
                ft.Divider(height=T.SPACE_24, color=p["outline"]),
                ft.Column([ft.Text("Active Sessions", size=T.TEXT_SM, weight=ft.FontWeight.W_600, color=p["muted"]), pair_rows], spacing=T.SPACE_16),
                ft.Divider(height=T.SPACE_24, color=p["outline"]),
                ft.Column([ft.Text("Exercises", size=T.TEXT_SM, weight=ft.FontWeight.W_600, color=p["muted"]), exercise_rows], spacing=T.SPACE_16),
            ],
            spacing=T.SPACE_32,
            scroll=ft.ScrollMode.AUTO,
            expand=True,
        ),
        padding=T.SPACE_32,
        expand=True,
    )
