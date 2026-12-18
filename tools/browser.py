
import webbrowser
from urllib.parse import quote_plus


def open_website(site):

    websites = {
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "github": "https://www.github.com",
        "linkedin": "https://www.linkedin.com",
        "gmail": "https://mail.google.com"
    }

    site = site.lower().strip()

    if site not in websites:
        return "Website is not in the approved list."

    webbrowser.open(websites[site])

    return f"Opening {site}."


def search_google(query):

    url = "https://www.google.com/search?q=" + quote_plus(query)

    webbrowser.open(url)

    return f"Searching Google for {query}."
