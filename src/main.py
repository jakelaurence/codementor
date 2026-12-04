import flet as ft
from services.api_client import ApiClient
from security.rbac import guard_route, Role
from components import theme as T
from components import theme as T, ui as U
from views.shared.register import register_view
from views.shared.help_settings import settings_view, help_view
from views.create_admin import create_admin_view
from views.records import records_view
from views.admin import admin_view
from views.audit_viewer import audit_viewer_view
from views.about import about_view
from views.apprentice.dashboard import apprentice_dashboard_view
from views.apprentice.diagnostic import diagnostic_view
from views.apprentice.skill_profile import skill_profile_view
from views.apprentice.mentor_matches import mentor_matches_view
from views.mentor.mastery import mastery_view
from views.mentor.pairing_requests import pairing_requests_view
from views.mentor.dashboard import mentor_dashboard_view
from views.mentor.mentee_dashboard import mentee_dashboard_view


LOGO_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="70" height="70" viewBox="0 0 70 70">'
    '<rect width="70" height="70" rx="14" fill="%s"/>'
    '<rect x="14" y="14" width="42" height="42" rx="6" fill="none" stroke="white" stroke-width="2"/>'
    '<path d="M19 36 h32 M19 44 h32 M24 28 v8 h8 v8 h8 v8 h4 v-8 h8 v-8 h8 v8 h2" fill="none" stroke="white" stroke-width="1.5"/>'
    "</svg>"
)


async def main(page: ft.Page):
    page.title = "CodeMentor"
    page.theme_mode = ft.ThemeMode.SYSTEM
    page.theme = T.build_light_theme()
    page.dark_theme = T.build_dark_theme()
    page.window_width = 1150
    page.window_height = 850
    page.window_centered = True
    page.padding = T.SPACE_32

    api = ApiClient()
    session = {"role": None, "user_id": None, "dark_mode": False}

    def theme_mode():
        return ft.ThemeMode.DARK if session["dark_mode"] else ft.ThemeMode.LIGHT

    def colors():
        return T.get_colors(theme_mode())

    view_container = ft.Container(expand=True)

    def swap(view):
        view.opacity = 0.0
        view.animate_opacity = ft.Animation(250, ft.AnimationCurve.EASE_OUT)
        view_container.content = view
        page.update()
        view.opacity = 1.0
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
        elif session["role"] == "admin":
            show_admin()
        else:
            swap(build_login_view())

    def build_login_view():
        p = colors()

        username = ft.TextField(
            label="Username",
            prefix_icon=ft.Icons.PERSON_OUTLINE,
            border_radius=T.RADIUS_MD,
            border_color=p["outline"],
        )
        password = ft.TextField(
            label="Password",
            password=True,
            can_reveal_password=True,
            prefix_icon=ft.Icons.LOCK_OUTLINE,
            border_radius=T.RADIUS_MD,
            border_color=p["outline"],
        )
        error = ft.Text("", color=p["weak"], visible=False)

        def login_click(e):
            user = api.login(username.value.strip(), password.value)
            if "role" in user:
                session.update(role=user["role"], user_id=user["user_id"], username=user.get("username", username.value.strip()))
                menu_btn.visible = True
                page.update()
                refresh_menu_visibility()
                route_to_home()
            else:
                error.value = "Invalid username or password."
                error.visible = True
                page.update()

        # quick_login removed: no demo credentials in production flow

        brand_logo = ft.Image(src=LOGO_SVG % p["seed"], width=72, height=72)

        form_column = ft.Column(
            [
                ft.Row(
                    [
                        brand_logo,
                        ft.Column(
                            [
                                ft.Text("CodeMentor", size=36, weight=ft.FontWeight.BOLD, color=p["seed_dark"]),
                                ft.Text("Real-Time Skill Gap Assessment & Peer Mentoring", color=p["muted"], size=12),
                            ],
                            spacing=2,
                            alignment=ft.MainAxisAlignment.CENTER,
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                ft.Divider(height=T.SPACE_16, color=p["outline"]),
                username,
                password,
                error,
                U.primary_button("Sign In", on_click=login_click, width=340, theme_mode=theme_mode()),
                ft.Row(
                    [
                        ft.Text("Don't have an account?", size=12, color=p["muted"]),
                        ft.TextButton(
                            "Sign Up",
                            on_click=lambda _: swap(
                                register_view(
                                    page,
                                    api,
                                    theme_mode(),
                                    on_success=lambda: swap(build_login_view()),
                                    on_back=lambda: swap(build_login_view()),
                                )
                            ),
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                ft.Text("Contact your administrator for account access.", size=12, color=p["muted"], text_align=ft.TextAlign.CENTER),
                ft.Container(height=T.SPACE_8),
                ft.Text("Demo credentials: apprentice / password  |  mentor / password  |  admin / password", size=11, color=p["muted"], text_align=ft.TextAlign.CENTER, italic=True),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=T.SPACE_24,
        )

        return ft.Container(
            content=ft.Container(
                content=form_column,
                padding=T.SPACE_32,
                bgcolor=p["surface"],
                border=ft.Border.all(1.5, p["outline"]),
                border_radius=T.RADIUS_MD,
                width=440,
            ),
            alignment=ft.Alignment(0, 0),
            expand=True,
        )

    def build_unauthorized_view():
        p = colors()
        return ft.Container(
            content=ft.Column(
                [
                    ft.Icon(ft.Icons.LOCK_OUTLINE, size=100, color=p["weak"]),
                    ft.Text("Access Restricted", size=30, weight=ft.FontWeight.BOLD, color=p["weak"]),
                    ft.Text("You do not have permission to view this page.", size=16, color=p["muted"]),
                    U.primary_button("Return to Dashboard", on_click=lambda _: route_to_home(), width=280, theme_mode=theme_mode()),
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
        swap(apprentice_dashboard_view(page, api, session["user_id"], apprentice_nav(), theme_mode()))

    def apprentice_nav():
        return {
            "dashboard": show_apprentice_dashboard,
            "diagnostic": show_diagnostic,
            "skill_profile": show_skill_profile,
            "mentor_matches": show_mentor_matches,
        }

    def show_diagnostic():
        swap(diagnostic_view(page, api, on_back=show_apprentice_dashboard, on_submit=show_skill_profile, theme_mode=theme_mode()))

    def show_skill_profile():
        swap(
            skill_profile_view(
                page,
                api,
                session["user_id"],
                on_back=show_apprentice_dashboard,
                on_find_mentors=show_mentor_matches,
                theme_mode=theme_mode(),
            )
        )

    def show_mentor_matches():
        swap(mentor_matches_view(page, api, theme_mode=theme_mode(), on_back=show_apprentice_dashboard))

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
                theme_mode=theme_mode(),
            )
        )

    def show_admin():
        swap(admin_view(page, api, session, theme_mode(), on_back=route_to_home))

    def show_records():
        swap(records_view(page, api, session, theme_mode(), on_back=route_to_home))

    def show_admin():
        swap(admin_view(page, api, session, theme_mode(), on_back=route_to_home))

    def show_audit():
        swap(audit_viewer_view(page, api, session, theme_mode(), on_back=route_to_home))

    def show_about():
        swap(about_view(page, theme_mode(), on_back=route_to_home))

    def toggle_dark_mode(e):
        session["dark_mode"] = not session["dark_mode"]
        tm = theme_mode()
        page.theme_mode = tm
        p = colors()
        page.bgcolor = p["surface"]
        dark_switch.value = session["dark_mode"]
        page.update()
        if session["role"] == "apprentice":
            show_apprentice_dashboard()
        elif session["role"] == "mentor":
            show_mentor_dashboard()
        else:
            swap(build_login_view())

    def show_menu(e):
        toggle_drawer()

    def toggle_drawer():
        drawer.width = 280 if drawer.width == 0 else 0
        page.update()

    def close_drawer():
        drawer.width = 0
        page.update()

    p = colors()

    tile_admin = ft.ListTile(
        leading=ft.Icon(ft.Icons.ADMIN_PANEL_SETTINGS, size=20, color=p["base"]),
        title=ft.Text("Administration", color=p["base"]),
        on_click=lambda _: close_drawer_and_route(show_admin),
        visible=False,
    )
    tile_audit = ft.ListTile(
        leading=ft.Icon(ft.Icons.FACT_CHECK, size=20, color=p["base"]),
        title=ft.Text("Audit Log", color=p["base"]),
        on_click=lambda _: close_drawer_and_route(show_audit),
        visible=False,
    )

    def refresh_menu_visibility():
        role = session["role"]
        is_admin = role == "admin"
        tile_admin.visible = is_admin
        tile_audit.visible = is_admin
        page.update()

    drawer = ft.Container(
        content=ft.Column(
            [
                ft.Container(
                    content=ft.Text("Menu", size=T.TEXT_XL, weight=ft.FontWeight.BOLD, color=p["base"]),
                    padding=T.SPACE_24,
                    alignment=ft.Alignment(0, 0),
                ),
                ft.Divider(height=T.SPACE_12, color=p["outline"]),
                ft.ListTile(
                    leading=ft.Icon(ft.Icons.DASHBOARD, size=20, color=p["base"]),
                    title=ft.Text("Dashboard", color=p["base"]),
                    on_click=lambda _: close_drawer_and_route(route_to_home),
                ),
                ft.ListTile(
                    leading=ft.Icon(ft.Icons.LIST_ALT, size=20, color=p["base"]),
                    title=ft.Text("Records", color=p["base"]),
                    on_click=lambda _: close_drawer_and_route(show_records),
                ),
                tile_admin,
                tile_audit,
                ft.ListTile(
                    leading=ft.Icon(ft.Icons.INFO_OUTLINE, size=20, color=p["base"]),
                    title=ft.Text("About", color=p["base"]),
                    on_click=lambda _: close_drawer_and_route(show_about),
                ),
                ft.ListTile(
                    leading=ft.Icon(ft.Icons.PERSON, size=20, color=p["base"]),
                    title=ft.Text("User Profile", color=p["base"]),
                    on_click=lambda _: close_drawer_and_route(lambda: swap(settings_view(page, theme_mode(), session, on_back=route_to_home))),
                ),
                ft.ListTile(
                    leading=ft.Icon(ft.Icons.HELP_OUTLINE, size=20, color=p["base"]),
                    title=ft.Text("Help", color=p["base"]),
                    on_click=lambda _: close_drawer_and_route(lambda: swap(help_view(page, theme_mode(), on_back=route_to_home))),
                ),
                ft.ListTile(
                    leading=ft.Icon(ft.Icons.LOGOUT, size=20, color=p["base"]),
                    title=ft.Text("Sign Out", color=p["base"]),
                    visible=True,
                    on_click=lambda _: close_drawer_and_route(logout),
                ),
            ],
            spacing=0,
        ),
        width=0,
        bgcolor=p["surface"],
        padding=ft.Padding.symmetric(vertical=T.SPACE_24),
        animate=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
        left=0,
        top=0,
        bottom=0,
        border=ft.Border(right=ft.BorderSide(1, p["outline"])),
    )

    def close_drawer_and_route(action):
        close_drawer()
        action()

    # Persistent UI elements with subtle styling
    dark_switch = ft.Switch(label="Dark Mode", value=session["dark_mode"], on_change=toggle_dark_mode)
    menu_btn = ft.IconButton(icon=ft.Icons.MENU, on_click=show_menu, tooltip="Menu", visible=False)
    top_bar = ft.Row([dark_switch, menu_btn], alignment=ft.MainAxisAlignment.END)

    page.add(
        ft.Stack(
            [
                ft.Column([top_bar, view_container], expand=True),
                drawer,
            ],
            expand=True,
        )
    )
    swap(build_login_view())

    def logout():
        session.update(role=None, user_id=None)
        menu_btn.visible = False
        tile_admin.visible = False
        tile_audit.visible = False
        drawer.width = 0
        page.update()
        swap(build_login_view())

if __name__ == "__main__":
    ft.run(main)
