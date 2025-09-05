'''
Real_World Example: MultiThreading for I/O bound Tasks
Scenario: Web Scrapping
Web Scrapping often invovles making numerous network requests to fetch web pages.
There tasks are I/O bound because they spens a lot of tie in waiting for responses from servers.
MultiThreading significantly improve the performance by allowing multiple web pages to be fetched concurrently.
'''

'''
https://python.langchain.com/docs/introduction/
https://python.langchain.com/docs/tutorials/
https://python.langchain.com/docs/how_to/
https://python.langchain.com/docs/concepts/

'''

import threading
import requests # type: ignore
from bs4 import BeautifulSoup # type: ignore

urls = [
'https://python.langchain.com/docs/introduction/',

'https://python.langchain.com/docs/tutorials/',

'https://python.langchain.com/docs/how_to/',

'https://python.langchain.com/docs/concepts/'
]

## Define a function to fetch the data from the url

def fetch_content(url):
    response = requests.get(url) #this request get the content from url
    soup = BeautifulSoup(response.content,'html.parser') # it gives the text inside the  html page
    print(f"content in those Urls are: {soup.text} from {url}")


## Create a list of Threads

threads = []

for url in urls:
    thread = threading.Thread(target=fetch_content,args=(url,))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("ALL URLS ARE Fetched")





