# help.py = help page system

import os, os.path
import re

import markdown
from markdown.extensions.toc import TocExtension
from markdown.extensions.codehilite import CodeHiliteExtension

from ulib import butil
from ulib.butil import dpr, dpx, prvars

import config

import allpages
from allpages import app, jinjaEnv

#---------------------------------------------------------------------

markdownProcessor = markdown.Markdown(extensions=[
    'extra',
    'sane_lists',
    'toc',
    CodeHiliteExtension(guess_lang=False),
])

def md(s):
    """ Convert markdown to html

    Uses the Python Markdown library to do this.
    See: <http://packages.python.org/Markdown/>
    """
    h = markdownProcessor.convert(s)
    return h


def convertQuickLinks(s):
    """ Converts [[xxx]] -> [xxx](xxx)
    @param s [str] containing markdown source
    @return [str]
    """
    QUICKLINK_RE = r"\[\[([A-Za-z0-9_ ]+)\]\]"
    REPLACE_WITH = r"[\1](\1)"
    r = re.sub(QUICKLINK_RE, REPLACE_WITH, s)
    return r


def getArticleBody(name):
    """ given an article name, return the body of the article.
    @return [str] html
    """
    articlePan = butil.join(os.path.dirname(__file__),
        "help", name + ".md")
    dpr(f"{name=} {articlePan=}")
    if butil.fileExists(articlePan):
        src = butil.readFile(articlePan)
        s2 = convertQuickLinks(src)
        #prvars("src s2")
        r = md(s2)
        return r
    else:
        return "<p>(%s does not exist)</p>\n" % (htmlEscape(name),)


def getIndex(name):
    """ get an index of a directory.
    @param name :: str = the pathname to the directory
    @return::str = html
    """
    dpx("name")
    if name=="index":
        dirPan = butil.join(os.path.dirname(__file__), "help")
    else:
        dirName = name[:-6]
        dirPan = butil.join(os.path.dirname(__file__), "help", dirName)

    fns, dirs = butil.getFilesDirs(dirPan)
    fns = sorted([fn[:-3]
                  for fn in fns
                  if fn[-3:]==".md" and not fn[:1]=="~"])
    dirs = sorted(dirs)

    loc = ""
    if name != "index":
        loc = " in " + name[:-5]
    h = "<h1>Index of help articles{}</h1>\n\n<p>".format(loc)
    for fn in fns:
        h += "<a href='{fn}'>{fn}</a> - {text}<br>\n".format(
            fn = fn,
            text = getTitle(butil.join(dirPan, fn+".md"))
        )
    ##//for


    if name!="index":
        nameSplit = name.split("/")
        newName = nameSplit[:-2] + ['index']
        url = "/".join(newName)
        prvars("nameSplit newName url")
        h += ("<a href='/help/{url}'><i class='fa fa-folder-o'></i> "
              "/{url}</a> - up one level<br>\n").format(
            url = url
        )

    if dirs:
        for d in dirs:
            h += ("<a href='{url}/index'><i class='fa fa-folder'></i> "
                  "{text}</a><br>\n").format(
                url = d,
                text = d
            )
        #//for
        h += "</p>\n"

    return h

def getTitle(pan):
    """ get the title of a help article
    @param pan [str] full pathname to the article
    """
    src = butil.readFile(pan).decode('utf-8', 'ignore')
    lines = src.split("\n")
    prvars()
    if len(lines)==0: return ""
    return lines[0][1:].strip()


#---------------------------------------------------------------------

@app.route('/help/<path:art>')
def help(art):
    if art=="index" or art[-6:]=="/index":
        contents = getIndex(art)
    else:
        contents = getArticleBody(art)

    helpTem = jinjaEnv.get_template("help.html")
    h = helpTem.render(
        title = "Help1",
        contents = contents
    )
    return h



#end

