from nicegui import ui


def show_footer():
    ui.add_head_html(
        '<script src="https://kit.fontawesome.com/a60f3b2a9f.js" crossorigin="anonymous"></script>'
    )

    # Using orange-600 for a "red-orange" feel as requested.
    with ui.element("div").classes("bg-blue-500 w-full px-10 py-5 text-black"):
        with ui.row().classes(
            "justify-center w-full items-center text-4xl font-bold mb-4"
        ):
            ui.label("Event Connect").classes("text-white font-poppins")

        with ui.row().classes("items-center justify-center mb-8 gap-0"):
            ui.input(placeholder="Enter your mail").props("outlined").classes(
                "bg-white w-64"
            )
            ui.button("Subscribe").props("color=blue").classes("px-15 py-4")

        ui.html("<hr>").classes("mt-16")

        with ui.element("div").classes(
            "flex flex-row justify-between text-white px-4 py-8 item-center text-center"
        ):
            with ui.row():
                ui.label("English")
                ui.label("French")
                ui.label("Twi")
                ui.label("Hindi")
                ui.label("Chinese")

            with ui.row().classes(
                "text-white text-xl flex flex-row justify-center item-center"
            ):
                ui.html('<i class="fa-brands fa-facebook"></i>')
                ui.html('<i class="fa-brands fa-twitter"></i>')
                ui.html('<i class="fa-brands fa-instagram"></i>')
                ui.html('<i class="fa-brands fa-linkedin"></i>')

            with ui.row():
                ui.html("<p> Non Copyright; 2025 Upload by Bernie</p>")
