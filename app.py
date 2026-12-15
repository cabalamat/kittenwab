# app.py = main module

from flask import Flask, send_file, render_template

import config
print(f"{config.APP_NAME=}")
print(f"{config.PORT=}")
print(f"{config.DEBUG=}")

import allpages
from allpages import app, jinjaEnv

#---------------------------------------------------------------------


@app.route("/")
def index():
    '''
    h = render_template("front.html",
        title=config.APP_TITLE,
        longName=config.APP_LONG_NAME,
    )
    '''
    tem = jinjaEnv.get_template("front.html")
    h = tem.render(
        title=config.APP_TITLE,
        longName=config.APP_LONG_NAME
    )
    return h

if __name__ == "__main__":
    app.run(port=config.PORT, debug=config.DEBUG)

#end
