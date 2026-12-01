import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        soglia_str = self._view.importo_medio_minimo.value
        if soglia_str is None or soglia_str.strip() == "":
            self._view.show_alert("Inserire un valore numerico per la soglia!")
            return

        try:
            threshold = float(soglia_str)
        except ValueError:
            self._view.show_alert("Inserire un valore numerico valido!")
            return

        if threshold < 0:
            self._view.show_alert("Inserire un valore maggiore o uguale a 0!")
            return

        self._model.costruisci_grafo(threshold)

        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Filiali: {self._model.get_num_nodes()}")
        )
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Collegamenti: {self._model.get_num_edges()}")
        )

        edges = self._model.get_all_edges()
        i = 1
        for u, v, peso in edges:
            self._view.lista_visualizzazione.controls.append(
                ft.Text(f"{i}) [{u} -> {v}] -- Importo medio per bonifico: € {peso:.2f}")
            )
            i += 1

        self._view.update()
