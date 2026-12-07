import mysql.connector

def sla_score_op(naam: str, score: int):
    try:
        verbinding = mysql.connector.connect(
            host="localhost",
            user="root",
            password="fcm8oql6",
            database="hogerlager"
        )
        cursor = verbinding.cursor()
        query = "INSERT INTO resultaten (spelernaam, score) VALUES (%s, %s)"
        waarde = (naam, score)
        cursor.execute(query, waarde)
        verbinding.commit()
    except mysql.connector.Error as fout:
        print(f"Fout bij opslaan in database: {fout}")
    finally:
        if 'verbinding' in locals() and verbinding.is_connected():
            cursor.close()
            verbinding.close()

def toon_top_5():
    try:
        verbinding = mysql.connector.connect(
            host="localhost",
            user="root",
            password="fcm8oql6",
            database="hogerlager"
        )
        cursor = verbinding.cursor()

        query = "SELECT spelernaam, score, gespeeld_op FROM resultaten ORDER BY score DESC LIMIT 5"
        cursor.execute(query)
        resultaten = cursor.fetchall()

        print("\n----------------------------------------------")
        print("              TOP 5 HIGHSCORES              ")
        print("----------------------------------------------")
        if not resultaten:
            print("Nog geen highscores bekend, speel meer man.")
        else:
            for index, (naam, score, datum) in enumerate(resultaten, start=1):
                print(f"{index}. {naam} - Score: {score} (op {datum})")
        print("----------------------------------------------\n")

    except mysql.connector.Error as fout:
        print(f"Fout bij ophalen van highscores: {fout}")
    finally:
        if 'verbinding' in locals() and verbinding.is_connected():
            cursor.close()
            verbinding.close()