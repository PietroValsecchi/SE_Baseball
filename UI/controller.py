import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model


    def handle_crea_grafo(self, e):
        """ Handler per gestire creazione del grafo """""
        # TODO

    def handle_dettagli(self, e):
        """ Handler per gestire i dettagli """""
        # TODO

    def handle_percorso(self, e):
        """ Handler per gestire il problema ricorsivo di ricerca del percorso """""
        # TODO

    """ Altri possibili metodi per gestire di dd_anno """""
    def popola_dd(self):
        anni=self._model.get_anni()
        self._view.dd_anno.options.clear()
        for a in anni:
            self._view.dd_anno.options.append(ft.dropdown.Option(key=str(a[0]), text=str(a[0])))
        self._view.page.update()

    def prendi_squadre(self, e):
        year = self._view.dd_anno.value
        squadre = self._model.get_squadre(year)
        self._view.txt_out_squadre.controls.clear()
        self._view.txt_out_squadre.controls.append(ft.Text(f"Numero di squadre: {len(squadre)}"))
        for s in squadre:
            self._view.txt_out_squadre.controls.append(ft.Text(f"{s}"))
        self._view.page.update()
