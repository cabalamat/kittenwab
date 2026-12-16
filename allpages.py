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
#thisDir = os.path.dirname(os.path.realpath(__file__))
#templateDir = butil.join(thisDir, "templates")
#jinjaEnv.loader = jinja2.FileSystemLoader(templateDir)

# add some constants from config:
CONFIG_NAMES = ['APP_TITLE', 'APP_LONG_NAME', 'APP_LOGO',
                'APP_NAME', 'DB_NAME',
                'PORT', 'DEBUG']
for vn in CONFIG_NAMES:
    jinjaEnv.globals[vn] = config.__dict__[vn]

#---------------------------------------------------------------------
# utility functions


def htmlEscape(s):
    return html.escape(s)
htmlEsc = htmlEscape

#---------------------------------------------------------------------
# debugging


#---------------------------------------------------------------------

#end
