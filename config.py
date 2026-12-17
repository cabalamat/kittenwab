# config.py = configuration data

from markupsafe import Markup, escape

#---------------------------------------------------------------------
# Application customisation

# title on web pages
APP_TITLE = "KittenWAB"
APP_LONG_NAME = "Kitten Web Application Base"
APP_LOGO = Markup("<i class='fas fa-cat fa-flip-horizontal'></i>")

# unique identifier for the app, typically the same as its directory
# in ~/sproj/ , the name in git etc
APP_NAME = "kittenwab"

# the database (if there is one). Typically the same as APP_NAME
DB_NAME = APP_NAME


#===== colours for headers, top bar, etc.


#---------------------------------------------------------------------
# Flask

# port we are running on
PORT = 5502

# Run in debug mode?
DEBUG = True

#---------------------------------------------------------------------
