import flet as ft
from pytube import YouTube
import os
from tkinter import Tk


def main(page):
    url = ft.TextField(label="URL",
                       autofocus=True)
    # RutaD = ft.TextField(label="Ruta de descarga",
    #                    autofocus=True)

    dlalta = ft.ElevatedButton("Descargar en alta Calidad")
    dlbaja = ft.ElevatedButton("Descargar en baja Calidad")
    dlaudio = ft.ElevatedButton("Descargar Audio")

    def btn1_click(e):
        current_folder = os.getcwd()
       # current_folder = RutaD
        yt = YouTube(url.value)
        video = yt.streams.get_highest_resolution()
        video.download(output_path=current_folder)

    def btn2_click(e):
        current_folder = os.getcwd()
        # current_folder = RutaD
        yt = YouTube(url.value)
        video = yt.streams.get_lowest_resolution()
        video.download(output_path=current_folder)

    def btn3_click(e):
        current_folder = os.getcwd()
        # current_folder = RutaD
        yt = YouTube(url.value)
        video = yt.streams.get_audio_only()
        video.download(output_path=current_folder)

    dlalta.on_click = btn1_click
    dlbaja.on_click = btn2_click
    dlaudio.on_click = btn3_click
    page.add(
        url,
        # RutaD,
        dlalta,
        dlbaja,
        dlaudio
    )


ft.app(target=main)
