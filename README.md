# Server-Hub

This is used for development purposes. 

Installations:
This require the following libraries:
-Django (python -m pip install Django)
-Django Channels (pip install channels)
-Django daphne (python -m pip install daphne)

(Devs should add a comment for each section of the added code to tell the difference between what is something that devs added vs code that is part of the templete.)

Files that has/will be modified for development (non-modified files should be left alone unless needed too)
-ServerHub.settings.py (installing apps and setting up the server before starting up)
-ServerHub.urls.py (added path to access the whiteboard.urls.py)
-whiteboard.templates.whiteboard.lobby.html(home page)

To run the application, run this command in terminal in Project:

Project % python manage.py runserver