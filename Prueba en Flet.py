import time
import flet as ft


def main(page: ft.Page):
    t = ft.Text(color="green")
    page.add(t)
    for i in range(10, -1, -1):
        t.value = f"{i}"
        page.update()
        time.sleep(1)
        if i == 0:
            t.value = f"Congratuletions"
            page.update()
    page.add(
        ft.Row(controls=[
            ft.Text("A"),
            ft.Text("B"),
            ft.Text("C")
        ])
    )


ft.app(target=main)
