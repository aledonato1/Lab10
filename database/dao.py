from database.DB_connect import DBConnect
from model.filiale import Filiale
from model.collegamento import Collegamento

class DAO:
    def get_all_filiali(self):
        cnx = DBConnect.get_connection()
        if cnx is None:
            print("Errore di connessione al database")
            return []

        cursor = cnx.cursor(dictionary=True)
        query = """SELECT * FROM filiale"""
        cursor.execute(query)

        result = []
        for row in cursor:
            filiale = Filiale(
                id=row["id"],
                codice=row["codice"],
                nome=row["nome"],
                citta=row["citta"],
                provincia=row["provincia"],
                latitudine=row["latitudine"],
                longitudine=row["longitudine"]
            )
            result.append(filiale)

        cursor.close()
        cnx.close()
        return result

    def get_all_collegamenti(self):
        cnx = DBConnect.get_connection()
        if cnx is None:
            print("Errore di connessione al database")
            return []

        cursor = cnx.cursor(dictionary=True)
        query = """
            SELECT LEAST(id_filiale_origine, id_filiale_destinazione) AS id_f1,
                   GREATEST(id_filiale_origine, id_filiale_destinazione) AS id_f2,
                   SUM(importo) AS somma_importi,
                   COUNT(*) AS num_bonifici
            FROM bonifico
            WHERE id_filiale_origine <> id_filiale_destinazione
            GROUP BY LEAST(id_filiale_origine, id_filiale_destinazione),
                     GREATEST(id_filiale_origine, id_filiale_destinazione)
            ORDER BY id_f1, id_f2
        """
        cursor.execute(query)

        result = []
        for row in cursor:
            collegamento = Collegamento(
                id_filiale_1=row["id_f1"],
                id_filiale_2=row["id_f2"],
                somma_importi=float(row["somma_importi"]),
                num_bonifici=int(row["num_bonifici"])
            )
            result.append(collegamento)

        cursor.close()
        cnx.close()
        return result