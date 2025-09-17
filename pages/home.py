from nicegui import ui
from components.navbar import show_navbar
from components.footer import show_footer


@ui.page("/")
def show_home_page():
    show_navbar()
    ui.query(".nicegui-content").classes("m-0 p-0")

    # Hero page
    with ui.column().classes(
        " w-full h-screen bg-[url('/assets/concert.jpg')] bg-cover bg-center relative"
    ):
        ui.element("div").classes("absolute top-0 left-0 w-full h-full bg-black/50")

        with ui.column().classes(
            "relative z-10 w-full h-full flex justify-center items-center space-y-6 text-center font-poppins"
        ):

            ui.label().classes("font-poppins items-center")
            ui.label("WHERE EVERY EVENT").classes("text-5xl text-white")
            ui.label("FEELS LIKE HOME").classes("text-3xl text-white")

        with ui.row().classes(
            "bg-[#10107B] -mb-10 rounded-xl shadow-1g p-4 w-11/12 md:w-3/4 mx-auto flex justify-mt-10 justify-around space-x-4 z-20 animate-fadeIn"
        ):
            with ui.column().classes():
                Choose_Location = [
                    "Choose Location",
                    "Online",
                    "On Campus",
                    "Library",
                    "Private Venue",
                    "Cafe",
                    "City Center",
                    "Stadium",
                    "Auditorium",
                    "Conference Room",
                ]
                ui.select(
                    label="", value="Choose Location", options=Choose_Location
                ).props("dense outlined").classes("bg-white px-10")
            with ui.column():
                Choose_Event_Type = [
                    "Choose_Event_Type",
                    "Party",
                    "Meetup",
                    "Seminar",
                    "Workshop",
                    "Festival",
                    "Concert",
                    "Sports",
                    "Food & Drinks",
                ]
                ui.select(
                    label="", value="Choose_Event_Type", options=Choose_Event_Type
                ).props("dense outlined").classes("bg-white px-10")
            with ui.column():
                Choose_Date = [
                    "Choose_Date",
                    "Today",
                    "Monday",
                    "Tuesday",
                    "Wednesday",
                    "Thursday",
                    "Friday",
                    "Saturday",
                    "Sunday",
                ]
                ui.select(label="", value="Choose_Date", options=Choose_Date).props(
                    "dense outlined"
                ).classes("bg-white px-10")
            ui.button(icon="search").classes(
                "bg-deep-purple-600 text-white rounded-sm p-3 hover:bg-indigo-700"
            )

    # Upcoming Events

    with ui.row().classes("flex flex-row justify-between w-full items-center mt-20"):
        ui.label("Upcoming Events").classes("text-4xl font-bold")
        with ui.row():
            Weekdays = [
                "Weekdays",
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday",
                "Saturday",
                "Sunday",
            ]
            ui.select(label="", value="Weekdays", options=Weekdays).props(
                "dense outlined"
            )
            event_type = [
                "Event type",
                "Academic",
                "Concert" "Workshop",
                "Screening",
                "Lectures & Seminars",
            ]
            ui.select(label="", value="Event type", options=event_type).props(
                "dense outlined"
            )
            any_category = [
                "Any category",
                "Business",
                "Education",
                "Sports",
                "Technology",
            ]
            ui.select(label="", value="Any category", options=any_category).props(
                "dense outlined"
            )
    with ui.grid(columns=3).classes("w-full h-full"):
        for i in range(6):
            with ui.card().classes("w-full"):
                ui.image("/assets/pic.jpg").classes(
                    "w-full h-40 object-cover rounded-t-lg"
                )
                ui.label("Event").classes("text-2xl font-bold")
                ui.button("Register").classes(
                    "w-full bg-blue-500 text-white py-2 rounded-lg"
                )

    with ui.column().classes("items center self-center"):
        ui.button("Load More....").classes(
            "bg-blue-500 items-center mt-5 justify-center"
        )

    with ui.column().classes("bg-blue-500 w-full h-[300px] gap-10 mt-20"):

        with ui.grid(columns=2).classes("w-full h-full"):
            with ui.column().classes("relative"):
                ui.image("/assets/emoji.png").classes("w-[700px] absolute bottom-0")

            with ui.column().classes("gap-10 items-center mt-20"):
                ui.label("Make Your Own Event").classes("text-4xl font-bold text-white")
                ui.label("Create Your Own Experience").classes("text-xl text-white")
                ui.button("Create Event").classes("bg-blue text-white text-bold")

    ui.image("assets/brand.png").classes("w-25 h-55")

    with ui.row().classes("w-full max-w-6xl mx-auto p-6"):
        ui.label("Trending Colleges").classes("text-4xl font-bold")

        with ui.grid(columns=3).classes("w-full"):
            with ui.card().classes("h-[25rem]"):
                ui.image("/assets/college.jpg").classes(
                    "w-full h-40 object-cover rounded-t-lg"
                )
                ui.label("Stanford University").classes(
                    "text-2xl text-blue-500 font-bold"
                )

            with ui.card().classes("w-full"):
                ui.image("/assets/college.jpg").classes(
                    "w-full h-40 object-cover rounded-t-lg"
                )
                ui.label("Harvard University").classes(
                    "text-2xl text-blue-500 font-bold"
                )

            with ui.card().classes("w-full"):
                ui.image("/assets/college.jpg").classes(
                    "w-full h-40 object-cover rounded-t-lg"
                )
                ui.label("MIT").classes("text-2xl text-blue-500 font-bold")

    with ui.column().classes("items center self-center"):
        ui.button("Load More....").classes(
            "bg-blue-500 items-center mt-5 justify-center"
        )

    with ui.column().classes("w-full max-w-6xl mx-auto p-6"):
        ui.label("Our Blogs").classes("text-4xl font-bold")

        with ui.grid(columns=3).classes("w-full gap-6"):
            for i in range(3):
                image_number = (i % 3) + 1
                with ui.card().classes("w-full"):
                    ui.image(f"/assets/eve.jpg").classes(
                        "w-full h-40 object-cover rounded-t-lg"
                    )
                    with ui.column().classes("p-4"):
                        ui.label(
                            "BestSeller Book Bootcamp - Write, Market & Publish Your Book - Lucknow"
                        ).classes("font-bold text-sm text-blue-500")
                        ui.label("Saturday, March 18, 9:30PM").classes(
                            "text-xs text-gray-500"
                        )
                        ui.label("ONLINE EVENT - Attend anywhere").classes(
                            "text-xs text-gray-400 mt-2"
                        )
    show_footer()
