# pages.py = various pages

import config

import allpages
from allpages import app, jinjaEnv

#---------------------------------------------------------------------

@app.route("/")
def index():
    tem = jinjaEnv.get_template("front.html")
    h = tem.render()
    return h

#---------------------------------------------------------------------

@app.route("/file")
def filePage():
    tem = jinjaEnv.get_template("file.html")
    h = tem.render()
    return h

#---------------------------------------------------------------------

@app.route("/edit")
def edit():
    tem = jinjaEnv.get_template("edit.html")
    h = tem.render()
    return h

#---------------------------------------------------------------------

@app.route("/view")
def view():
    tem = jinjaEnv.get_template("view.html")
    h = tem.render()
    return h

#---------------------------------------------------------------------

@app.route("/bitestrapDemo")
def bitestrapDemo():
    tem = jinjaEnv.get_template("bitestrapDemo.html")
    h = tem.render()
    return h

#---------------------------------------------------------------------

#end
