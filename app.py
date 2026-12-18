# app.py = main module

from flask import Flask, send_file, render_template

import config
print(f"{config.APP_NAME=}")
print(f"{config.PORT=}")
print(f"{config.DEBUG=}")

import allpages
from allpages import app, jinjaEnv

#>>>> imports for various pages
import pages # various pages
import help # help pages

#---------------------------------------------------------------------

if __name__ == "__main__":
    app.run(port=config.PORT, debug=config.DEBUG)

#end
