import webbrowser
import time

def open_websites():
    site_links = [
        "https://www.instagram.com/jacks.technologies?igsh=MXduZHlvaWtxbDA3OQ==/",
        "https://www.youtube.com/results?search_query=jackstechnologies",
        "https://www.jackstechnologies.com/"
        "https://jtlive.jackstechnologies.com/"

    ]

    for link in site_links:
        print("Opening: " + link)
        webbrowser.open(link)  # Open the link in the default browser
        time.sleep(5)  # Wait 10 seconds before opening the next link

open_websites()
