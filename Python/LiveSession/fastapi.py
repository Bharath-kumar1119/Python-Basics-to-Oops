import os
import yt_dlp

cur_dir = os.getcwd()

def download_video(link,id):
    youtube_dl_options={
        "format":"b",
        "outtmpl" :
    }