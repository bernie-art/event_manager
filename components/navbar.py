from nicegui import ui


def show_navbar():
    with ui.element("div").classes(
        "flex justify-between items-center w-full px-10 py-5"
    ):
        with ui.link("", "/create_event"):
            ui.label("Event Connect").classes("text-4xl font-bold")

        with ui.element("div").classes("flex items-center gap-5"):
            ui.button("Login", on_click=lambda: ui.navigate.to("/signin"))
            ui.button("Signup", on_click=lambda: ui.navigate.to("/signup"))
            ui.button("View Event", on_click=lambda: ui.navigate.to("/event"))
