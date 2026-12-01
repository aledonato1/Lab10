from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._dao = DAO()
        self._nodes = None
        self._edges = None
        self._id_map = {}
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        self.G.clear()
        self._id_map = {}

        self._nodes = self._dao.get_all_filiali()
        for filiale in self._nodes:
            self.G.add_node(filiale)
            self._id_map[filiale.id] = filiale

        self._edges = self._dao.get_all_collegamenti()
        for c in self._edges:
            importo_medio = c.somma_importi / c.num_bonifici
            if importo_medio >= threshold:
                f1 = self._id_map[c.id_filiale_1]
                f2 = self._id_map[c.id_filiale_2]
                self.G.add_edge(f1, f2, weight=importo_medio)

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return len(self.G.edges())

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return len(self.G.nodes())

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        risultato = []
        for u, v in self.G.edges():
            peso = self.G[u][v]["weight"]
            risultato.append((u, v, peso))
        return risultato
