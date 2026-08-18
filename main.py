import flet as ft


def main(page: ft.Page):
    # Configuration générale de la fenêtre
    page.title = "HP Coterie"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    def quandClique(e):
        label.value = "Bravo Dk3"
        page.update()
    label = ft.Text('Bonjour')

    # Correction : "ElevatedButton" avec une majuscule et le paramètre "text="
    bouton = ft.ElevatedButton('APPUYER ICI !')
    bouton.on_click = quandClique

    page.add(label, bouton)


ft.app(target=main)