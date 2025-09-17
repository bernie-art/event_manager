from nicegui import ui
from components.navbar import show_navbar


@ui.page("/create_event")
def show_create_event_page():
    show_navbar()

    with ui.column().classes("items-center w-full p-8"):
        # Page Title
        ui.label("Create Event").classes("text-3xl font-bold mb-6")

        # Event Title & Venue
        event_title = ui.input(
            label="Event Title", placeholder="Enter event title"
        ).classes("w-full max-w-2xl")
        event_venue = ui.input(
            label="Event Venue", placeholder="Enter event venue"
        ).classes("w-full max-w-2xl")

        # Time Inputs (side by side)
        with ui.row().classes("w-full max-w-2xl gap-4"):
            start_time = (
                ui.input(label="Start time", placeholder="Enter start time")
                .classes("w-full")
                .props("type=time")
            )
            end_time = (
                ui.input(label="End time", placeholder="Enter end time")
                .classes("w-full")
                .props("type=time")
            )

        # Date Inputs (side by side)
        with ui.row().classes("w-full max-w-2xl gap-4"):
            start_date = (
                ui.input(label="Start date", placeholder="Enter start date")
                .classes("w-full")
                .props("type=date")
            )
            end_date = (
                ui.input(label="End date", placeholder="Enter end date")
                .classes("w-full")
                .props("type=date")
            )

        # Event Description Section
        ui.label("Event Description").classes("text-2xl font-bold mt-10 mb-4")

        event_image = ui.upload(label="Event Image").classes("w-full max-w-2xl")
        event_description = ui.textarea(
            label="Event Description", placeholder="Type here..."
        ).classes("w-full max-w-2xl h-32")

        # Submit Button
        ui.button(
            "Create event",
            on_click=lambda: ui.notify(f"Event '{event_title.value}' created!"),
        ).classes("bg-purple-500 text-white px-6 py-2 rounded mt-6 w-full max-w-2xl")
