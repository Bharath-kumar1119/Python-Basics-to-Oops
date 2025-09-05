import threading
from pytube import YouTube  # type: ignore

urls = [
'https://youtu.be/Mo_9Bmp5yAM'
]

def download_video(url):
    yt = YouTube(url)
    print(f"Video Title: {yt.title}")
    try:
        stream = yt.streams.filter(progressive=True,file_extension='mp4').get_highest_resolution()
        
        if stream:
            stream.download()
            print(f"downloaded video: {yt.title}")
        else:
            print("No stream Found")
    except Exception as e:
            print(f"Error Downloading{url}: {str(e)}")

# create Threads

threads = []

for url in urls:
    thread = threading.Thread(target=download_video,args=(url,))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("Video is Downloaded")