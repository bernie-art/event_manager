from nicegui import ui, app
from pages.home import *
from pages.create_event import *
from pages.event import *
from pages.college import *
from pages.not_found import *
from pages.signin import *
from pages.signup import *


app.add_static_files("/assets", "assets")

ui.add_head_html(
    """
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&family=Courgette&family=Lobster&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css" />
    <link rel="stylesheet" href="/assets/reset.css" />
    <style>
      body {
        font-family: 'Poppins', sans-serif;
      }
      .font-poppins { font-family: 'Poppins', sans-serif; }
      .font-courgette { font-family: 'Courgette', cursive; }
      .font-lobster { font-family: 'Lobster', cursive; }
    </style>
    """
)
ui.run()
