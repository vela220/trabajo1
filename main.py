import flet as ft

def main(page: ft.page):
    page.title = "Calculadora de propinas"
    
    page.add(ft.Text(value="Hello, world"))

    page.add(ft.Text(
        value="Hola Mundo",
        size=24,
        color=ft.Colors.BLUE,
        weight=False,
        text_align=ft.TextAlign.CENTER,
        max_lines=2,
        overflow=ft.TextOverflow.ELLIPSIS
    ))

    page.add(ft.Image(
        src="https://picsum.photos/200/200",
        width=200,
        height=200,
        fit="cover",
        border_radius=ft.BorderRadius.all(10),
        repeat=ft.ImageRepeat.NO_REPEAT
    ))

    page.add(ft.Divider(height=10, thickness=2, color=ft.Colors.GREY_400))
    page.add(ft.Row([
        ft.VerticalDivider(width=10, thickness=2, color=ft.Colors.GREY_400)
    ]))


ft.run(main)