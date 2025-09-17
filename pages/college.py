from nicegui import ui
from components.navbar import show_navbar
from components.footer import show_footer


@ui.page("/college")
def show_college_page():
    show_navbar()
    # Main Banner Section
    with ui.column().classes("items-center w-full p-0 m-0"):
        ui.image("/assets/event.jpg").classes("w-full h-96 object-cover rounded-lg")

        with ui.column().classes("w-full max-w-5xl p-6"):
            ui.label("IIT Roorke").classes("text-2xl font-bold mb-2")
            ui.label(
                "DesignHub organized a 3D Modeling Workshop using Blender on 16th February at 5 PM. "
                "The workshop taught participants the magic of creating stunning 3D models and animations using Blender. "
                "It was suitable for both beginners and experienced users. The event was followed by a blender-render competition, "
                "which added to the excitement."
            ).classes("text-gray-600 mb-4")

    # Events Grid Section
    with ui.column().classes("w-full max-w-6xl mx-auto p-6"):
        ui.label("College Events").classes("text-2xl font-bold mb-6")

        with ui.grid(columns=3).classes("w-full gap-6"):
            for i in range(6):
                image_number = (i % 3) + 1
                with ui.card().classes("w-full"):
                    ui.image(f"/assets/eve.jpg").classes(
                        "w-full h-40 object-cover rounded-t-lg"
                    )
                    with ui.column().classes("p-4"):
                        ui.label(
                            "BestSeller Book Bootcamp - Write, Market & Publish Your Book - Lucknow"
                        ).classes("font-bold text-sm")
                        ui.label("Saturday, March 18, 9:30PM").classes(
                            "text-xs text-gray-500"
                        )
                        ui.label("ONLINE EVENT - Attend anywhere").classes(
                            "text-xs text-gray-400 mt-2"
                        )
    show_footer()
