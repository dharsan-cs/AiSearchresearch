import trafilatura

url = "https://www.geeksforgeeks.org/java/what-is-a-webcrawler-and-where-is-it-used/"

downloaded = trafilatura.fetch_url(url)

text = trafilatura.extract(downloaded)

with open("output.txt", "w", encoding="utf-8") as f:
    f.write(text)
