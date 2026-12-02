import flet as ft
from services.api_client import ApiClient
from auth.rbac import guard_route, Role
from components import theme as T
from views.shared.register import register_view
from views.apprentice.dashboard import apprentice_dashboard_view
from views.apprentice.diagnostic import diagnostic_view
from views.apprentice.skill_profile import skill_profile_view
from views.apprentice.mentor_matches import mentor_matches_view
from views.mentor.mastery import mastery_view
from views.mentor.pairing_requests import pairing_requests_view
from views.mentor.dashboard import mentor_dashboard_view
from views.mentor.mentee_dashboard import mentee_dashboard_view


async def main(page: ft.Page):
    page.title = "CodeMentor"
    page.theme_mode = ft.ThemeMode.SYSTEM
    page.theme = T.build_light_theme()
    page.dark_theme = T.build_dark_theme()
    page.window_width = 1050
    page.window_height = 850
    page.window_centered = True
    page.padding = T.SPACE_24

    api = ApiClient()
    session = {"role": None, "user_id": None, "dark_mode": False}

    view_container = ft.Container(expand=True)

    def swap(view):
        view_container.content = view
        page.update()

    def do_login(role_or_user):
        user = (
            role_or_user
            if isinstance(role_or_user, dict)
            else api.login(role_or_user, "password")
        )
        if "role" in user:
            session.update(role=user["role"], user_id=user["user_id"])
            route_to_home()

    def route_to_home():
        if session["role"] == "apprentice":
            show_apprentice_dashboard()
        elif session["role"] == "mentor":
            show_mentor_dashboard()
        else:
            swap(build_login_view())

    def build_login_view():
        username = ft.TextField(
            label="Username",
            value="apprentice",
            prefix_icon=ft.Icons.PERSON_OUTLINE,
            border_radius=T.RADIUS_MEDIUM,
            border_color=T.OUTLINE,
        )
        password = ft.TextField(
            label="Password",
            value="password",
            password=True,
            can_reveal_password=True,
            prefix_icon=ft.Icons.LOCK_OUTLINE,
            border_radius=T.RADIUS_MEDIUM,
            border_color=T.OUTLINE,
        )
        error = ft.Text("", color=T.WEAK, visible=False)

        async def login_click(e):
            user = api.login(username.value.strip(), password.value)
            if "role" in user:
                session.update(role=user["role"], user_id=user["user_id"])
                route_to_home()
            else:
                error.value = "Invalid username or password."
                error.visible = True
                page.update()

        def quick_login(role):
            user = api.login(role, "password")
            if "role" in user:
                session.update(role=user["role"], user_id=user["user_id"])
                route_to_home()

        return ft.Container(
            content=ft.Column(
                [
                    ft.Text("CodeMentor", size=32, weight=ft.FontWeight.BOLD, color=T.SEED_DARK),
                    ft.Text("Real-Time Skill Gap Assessment & Peer Mentoring", color="#757575"),
                    ft.Image(
                        src="https://picsum.photos/100/100",
                        width=80,
                        height=80,
                        border_radius=40,
                    ),
                    ft.Divider(height=T.SPACE_16),
                    username,
                    password,
                    error,
                    ft.Button(
                        "Sign In",
                        on_click=login_click,
                        width=320,
                        style=ft.ButtonStyle(
                            bgcolor=T.ACCENT,
                            color=ft.Colors.BLACK,
                            shape=ft.RoundedRectangleBorder(radius=T.RADIUS_MEDIUM),
                        ),
                    ),
                    ft.Row(
                        [
                            ft.Text("Don't have an account?", size=12, color=T.MUTED),
                            ft.TextButton(
                                "Sign Up",
                                on_click=lambda _: swap(
                                    register_view(
                                        page,
                                        api,
                                        on_success=lambda: swap(build_login_view()),
                                        on_back=lambda: swap(build_login_view()),
                                    )
                                ),
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),
                    ft.Row(
                        [
                            ft.Text("Quick Access:", size=12, color=T.MUTED),
                            ft.TextButton("Apprentice Demo", on_click=lambda _: quick_login("apprentice")),
                            ft.TextButton("Mentor Demo", on_click=lambda _: quick_login("mentor")),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=T.SPACE_20,
            ),
            padding=T.SPACE_32,
            expand=True,
        )

    def build_unauthorized_view():
        return ft.Container(
            content=ft.Column(
                [
                    ft.Icon(ft.Icons.LOCK_OUTLINE, size=100, color="#f44336"),
                    ft.Text("Access Restricted", size=30, weight=ft.FontWeight.BOLD, color="#f44336"),
                    ft.Text("You do not have permission to view this page.", size=16, color="#757575"),
                    ft.ElevatedButton("Return to Dashboard", on_click=lambda _: route_to_home()),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=T.SPACE_24,
            ),
            padding=T.SPACE_32,
            expand=True,
        )

    def show_apprentice_dashboard():
        if session["role"] != "apprentice":
            swap(build_unauthorized_view())
            return
        swap(apprentice_dashboard_view(page, api, session["user_id"], apprentice_nav()))

    def apprentice_nav():
        return {
            "dashboard": show_apprentice_dashboard,
            "diagnostic": show_diagnostic,
            "skill_profile": show_skill_profile,
            "mentor_matches": show_mentor_matches,
        }

    def show_diagnostic():
        swap(diagnostic_view(page, api, on_back=show_apprentice_dashboard, on_submit=show_skill_profile))

    def show_skill_profile():
        swap(
            skill_profile_view(
                page,
                api,
                session["user_id"],
                on_back=show_apprentice_dashboard,
                on_find_mentors=show_mentor_matches,
            )
        )

    def show_mentor_matches():
        swap(mentor_matches_view(page, api, on_back=show_apprentice_dashboard))

    def show_mentor_dashboard():
        if session["role"] != "mentor":
            swap(build_unauthorized_view())
            return
        swap(
            mentor_dashboard_view(
                page,
                api,
                session["user_id"],
                on_back=logout,
            )
        )

    def toggle_dark_mode(e):
        session["dark_mode"] = not session["dark_mode"]
        page.theme_mode = ft.ThemeMode.DARK if session["dark_mode"] else ft.ThemeMode.LIGHT
        dark_switch.value = session["dark_mode"]
        page.update()

    def show_menu(e):
        dlg = ft.AlertDialog(
            title=ft.Text("Menu"),
            content=ft.Column(
                [
                    ft.ListTile(
                        leading=ft.Icon(ft.Icons.SETTINGS, size=20),
                        title=ft.Text("Settings"),
                        on_click=lambda _: close_dlg(dlg, lambda: print("Settings")),
                    ),
                    ft.ListTile(
                        leading=ft.Icon(ft.Icons.HELP_OUTLINE, size=20),
                        title=ft.Text("Help"),
                        on_click=lambda _: close_dlg(dlg, lambda: print("Help")),
                    ),
                    ft.ListTile(
                        leading=ft.Icon(ft.Icons.LOGOUT, size=20),
                        title=ft.Text("Sign Out"),
                        on_click=lambda _: close_dlg(dlg, lambda: logout()),
                    ),
                ],
                tight=True,
            ),
        )
        page.overlay.append(dlg)
        dlg.open = True
        page.update()

    def close_dlg(dlg, action):
        dlg.open = False
        page.update()
        action()

    def logout():
        session.update(role=None, user_id=None)
        swap(build_login_view())

    # Persistent UI elements
    dark_switch = ft.Switch(label="Dark Mode", value=session["dark_mode"], on_change=toggle_dark_mode)
    menu_btn = ft.IconButton(icon=ft.Icons.MENU, on_click=show_menu)
    top_bar = ft.Row([dark_switch, menu_btn], alignment=ft.MainAxisAlignment.END)

    page.add(ft.Column([top_bar, view_container], expand=True))
    swap(build_login_view())


if __name__ == "__main__":
    ft.run(main)
