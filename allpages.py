# allpages.py = stuff relevant to all pages

import os, os.path
import html

from flask import Flask, request

from ulib import butil
from ulib.butil import dpx

import config

#---------------------------------------------------------------------

app = Flask(__name__)
app.config.from_object(config)

#---------------------------------------------------------------------
# jinja2 environment

import jinja2
from jinja2 import Template

jinjaEnv = app.jinja_env


#---------------------------------------------------------------------
# jinja2 globals

jinjaEnv.globals['APP_LOGO'] = config.APP_LOGO
jinjaEnv.globals['APP_TITLE'] = config.APP_TITLE
jinjaEnv.globals['APP_LONG_NAME'] = config.APP_LONG_NAME
jinjaEnv.globals['APP_NAME'] = config.APP_NAME
jinjaEnv.globals['DB_NAME'] = config.DB_NAME
jinjaEnv.globals['PORT'] = config.PORT

def helpPage():
    """ return the urul for the help page corresponding to the current
    page. This is used by the help system.
    """
    p = request.path[1:]
    r = p.split('/')[0]
    if r=="": r = "help"
    helpUrl = "/help/" + r
    return helpUrl
jinjaEnv.globals['helpPage'] = helpPage

def highlightPageIfCurrent(testUrl, *moreUrls):
    """ If the current page starts with (testUrl), highlight it
    by returning the code " class='active'".
    Otherwise return ""
    """
    urls = [testUrl] + list(moreUrls)
    p = request.path.lstrip("/")
    for url in urls:
        if p.startswith(url):
            return " class='active'"
    return ""
jinjaEnv.globals['hpic'] = highlightPageIfCurrent

def highlightPageExact(testUrl, *moreUrls):
    """ If the current page before the first '/' is (testUrl),
    highlight it by returning the code " class='active'".
    Otherwise return ""
    """
    urls = [testUrl] + list(moreUrls)
    p = request.path.lstrip("/")
    p1 = p.split("/")[0]
    for url in urls:
        if p1==url:
            return " class='active'"
    return ""
jinjaEnv.globals['hpex'] = highlightPageExact

#---------------------------------------------------------------------
# utility functions


def htmlEscape(s):
    return html.escape(s)
htmlEsc = htmlEscape

#---------------------------------------------------------------------
# debugging


#---------------------------------------------------------------------

#end
