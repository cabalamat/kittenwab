# front.py = front page

import config

import allpages
from allpages import app, jinjaEnv

#---------------------------------------------------------------------

@app.route("/")
def index():
    tem = jinjaEnv.get_template("front.html")
    h = tem.render(
        title=config.APP_TITLE,
        longName=config.APP_LONG_NAME
    )
    return h


#end
