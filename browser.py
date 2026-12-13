import os
import time

import requests
from bs4 import BeautifulSoup

os.environ["WEBKIT_DISABLE_DMABUF_RENDERER"] = "1"
# Optional fallback if still blank:
# os.environ["WEBKIT_DISABLE_COMPOSITING_MODE"] = "1"

import webview

tablist = []
current = 0
maxtab = 0

tab = webview.create_window(
        title="Lighter Browser",
        url="https://tns02025.github.io/Lighter-Browser/",
        width=1000,
        height=700,
        resizable=False)

def fetch_title(url):
    reqs = requests.get(url)
    soup = BeautifulSoup(reqs.text, 'html.parser')
    for title in soup.find_all('title'):
        return title.get_text()

def tabman():
    global current
    tabmanopt = 0
    while tabmanopt != "4": 
        print(f"""
You can choose one of the following options:
    1. New Tab
    2. Change Tab
        Current tab: {fetch_title(tablist[current])}
    3. Close Tab
    4. Quit""")
        tabmanopt = input("Select option: ")
        if tabmanopt == "1":
            webadr = input("Please specify web adress: ")
            if "https://" not in webadr:
                webadr = f"https://{webadr}"
            tab.load_url(webadr)
            tablist.append(webadr)
            current = len(tablist)-1
        if tabmanopt == "2":
            print("--- TAB LIST ---")
            for url in tablist:
                myindex = tablist.index(url)
                print(f"{myindex} | {fetch_title(url)}")
            current = int(input("Please select tab nr. you want to switch to: "))
            tab.load_url(tablist[current])
        if tabmanopt == "3":
            print("--- TAB LIST ---")
            for url in tablist:
                myindex = tablist.index(url)
                print(f"{myindex} | {fetch_title(url)}")
            delete = int(input("Please select tab nr. you want to delete: "))
            if delete == current:
                current -= 1
                tab.load_url(tablist[current])
            tablist.pop(delete)
    quit()

def browser_main():
    global tab
    time.sleep(3)
    print("""                                                                
 __    _     _   _              _____                           
|  |  |_|___| |_| |_ ___ ___   | __  |___ ___ _ _ _ ___ ___ ___ 
|  |__| | . |   |  _| -_|  _|  | __ -|  _| . | | | |_ -| -_|  _|
|_____|_|_  |_|_|_| |___|_|    |_____|_| |___|_____|___|___|_|  
        |___|                                                   """)
    print("Hi, Welcome to Lighter!")
    print("""
You can choose one of the following options:
    1. New Tab
    2. Quit""")
    opt = "3"
    validopt = ["1","2"]
    while opt not in validopt: 
        opt = input("Please choose: ")
        if opt == "1":
            webadr = input("Please specify web adress: ")
            print("Opening tab... May take a few seconds.")
            if "https://" not in webadr:
                webadr = f"https://{webadr}"
            tablist.append(webadr)
            tab.load_url(webadr)
            tabman()
        elif opt == "2":
            quit(0)
        


currentpath = os.getcwd()

webview.start(func=browser_main)