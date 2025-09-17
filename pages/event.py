from nicegui import ui
from components.navbar import show_navbar
from components.footer import show_footer


@ui.page("/event")
def show_event_page():
    show_navbar()

    # Background header image
    with ui.element("div").classes("relative w-full h-[400px]"):
        ui.image("/assets/concerts.jpg").classes("object-cover w-full h-full")
        with ui.element("div").classes(
            "absolute inset-0  bg-opacity-40 flex flex-col justify-center px-12"
        ):
            ui.label("Dream world wide in Ghana").classes(
                "text-4xl font-bold text-white"
            )
            ui.label("Connect Event").classes("text-xl text-white mt-2")

            # Date & time card (floating on right)
            with ui.card().classes("absolute top-12 right-12 bg-white w-72"):
                ui.label("Date & time").classes("text-lg font-bold")
                ui.label("Saturday, March 18 2023, 9:30PM").classes(
                    "text-sm text-gray-700"
                )
                ui.button(
                    "Add to calendar", on_click=lambda: ui.notify("Added to calendar")
                ).props("flat color=primary")
                ui.button("Book now", on_click=lambda: ui.notify("Booked")).props(
                    "unelevated color=primary"
                ).classes("w-full")
                ui.button(
                    "Program promoter", on_click=lambda: ui.notify("Promoter details")
                ).props("flat").classes("w-full mt-2")
                ui.label("No Refunds").classes("text-xs text-gray-500 mt-2")

    # Main content section
    with ui.element("div").classes(
        "container mx-auto px-8 py-10 grid grid-cols-3 gap-12"
    ):

        # Left column: description + hours + contact
        with ui.column().classes("col-span-2 space-y-6"):
            ui.label("Description").classes("text-2xl font-bold")
            description = (
                "DesignHub organized a 3D Modeling Workshop using Blender on 16th February at 5 PM. "
                "The workshop taught participants the magic of creating stunning 3D models and animations using Blender. "
                "It was suitable for both beginners and experienced users. The event was followed by a blender-render competition, "
                "which added to the excitement."
            )
            ui.label(description).classes("text-gray-700 leading-relaxed")
            ui.label(description).classes("text-gray-700 leading-relaxed")

            ui.label("Hours").classes("text-2xl font-bold")
            ui.label("Weekdays hour: 7PM - 10PM").classes("text-gray-700")
            ui.label("Sunday hour: 7PM - 10PM").classes("text-gray-700")

            ui.label("Organizer Contact").classes("text-2xl font-bold")
            with ui.link("www.sneakypeeks.com", "https://www.sneakypeeks.com").classes(
                "text-blue-600 underline"
            ):
                pass
            ui.label("Refer the FAQ section for more detail").classes(
                "text-sm text-gray-600"
            )

        # Right column: location + tags + share
        with ui.column().classes("col-span-1 space-y-6"):
            ui.label("Event location").classes("text-2xl font-bold")
            # Create an interactive map centered on Ghana
            location = (7.9465, -1.0232)
            m = ui.leaflet(center=location, zoom=6).classes("w-full h-48 rounded-lg")
            m.marker(latlng=location)
            ui.label(
                "Dream world wide in Ghana\nDummy location generation model ..."
            ).classes("text-gray-700 text-sm")

            ui.label("Tags").classes("text-2xl font-bold")
            tags = ["Ghana event", "Accra event", "UI", "Seminar"]
            with ui.row().classes("flex flex-wrap gap-2"):
                for t in tags:
                    ui.label(t).classes("px-3 py-1 bg-gray-200 rounded text-sm")

            ui.label("Share with friends").classes("text-2xl font-bold")
            with ui.row().classes("gap-4"):
                # Use Font Awesome brand icons (fab) which are available from main.py
                for fa_icon, url in [
                    ("fab fa-facebook", "https://facebook.com"),
                    ("fab fa-whatsapp", "https://wa.me/"),
                    ("fab fa-linkedin", "https://linkedin.com"),
                    ("fab fa-twitter", "https://twitter.com"),
                ]:
                    ui.button(
                        icon=fa_icon, on_click=lambda url=url: ui.open(url)
                    ).props("round flat")

    # Other events section
    with ui.element("div").classes("container mx-auto px-8 py-10"):
        ui.label("Other events you may like").classes("text-2xl font-bold mb-6")
        with ui.row().classes("flex flex-wrap gap-6"):
            for i in range(6):
                with ui.card().classes("w-full"):
                    ui.image(
                        "https://images.unsplash.com/photo-1518972559570-7cc1309f3229"
                    ).classes("h-40 w-full object-cover")
                    ui.label(
                        "BestSeller Book Bootcamp - Write, Market & Publish Your Book - Lucknow"
                    ).classes("font-semibold text-sm mt-2")
                    ui.label("Saturday, March 18, 9:30PM").classes(
                        "text-xs text-gray-600"
                    )
                    ui.label("ONLINE EVENT - Attend anywhere").classes(
                        "text-xs text-gray-500 mt-1"
                    )

    show_footer()
