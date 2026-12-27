import sqlite3
import csv

def create_database():
   

    connection = sqlite3.connect("football.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS players (
        name TEXT PRIMARY KEY NOT NULL,
        position TEXT NOT NULL,
        minutes INTEGER NOT NULL,
        goals INTEGER NOT NULL,
        assists INTEGER NOT NULL);
    """)

    connection.commit()

    connection.close()

def add_player(name, position, minutes, goals, assists):

    connection= sqlite3.connect("football.db")

    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO players(name,position,minutes,goals,assists)
            VALUES(?,?,?,?,?)
            """, (name,position,minutes,goals,assists))
        

        connection.commit()
        print(f"{name} successfully added!")
    except sqlite3.IntegrityError:
        print(f"{name} could not be added: database constraint violated.")

    finally:

        connection.close()


def import_players(filename):
    with open(filename,"r") as file:
        reader= csv.DictReader(file)
        
        for row in reader:

            name=row["name"].strip()
            position=row["position"].strip()
            minutes=int(row["minutes"])
            goals=int(row["goals"])
            assists=int(row["assists"])

            add_player(name,position,minutes,goals,assists)

def get_players():

    conn=sqlite3.connect("football.db")

    cursor=conn.cursor()

    cursor.execute("""
    SELECT * FROM PLAYERS
    """)

    results= cursor.fetchall()

    
    conn.close()

    return results

def filter_players(position, min_minutes):
    conn=sqlite3.connect("football.db")
    cursor=conn.cursor()

    cursor.execute("""
    SELECT * FROM players
    WHERE position = ? AND minutes >= ?
    """, (position,min_minutes))

    results= cursor.fetchall()

    conn.close()

    return results





def rank_players(position,min_minutes):

    conn=sqlite3.connect("football.db")
    cursor=conn.cursor()

    cursor.execute("""
    SELECT * FROM players
    WHERE position= ? AND minutes>=?
    ORDER BY goals DESC
    """, (position,min_minutes))

    results= cursor.fetchall()

    conn.close()

    return results

def find_top_assisters(position, min_minutes, min_assists):

    conn=sqlite3.connect("football.db")

    cursor=conn.cursor()

    cursor.execute("""
    SELECT * FROM players
    WHERE position==? AND minutes>=? AND assists >=?
    ORDER BY assists DESC
    """, (position,min_minutes,min_assists))

    results=cursor.fetchall()

    

    conn.close()

    return results

def calculate_per_90():

    conn=sqlite3.connect("football.db")

    cursor=conn.cursor()

    cursor.execute("""
        SELECT name,
            
           CASE
               WHEN minutes =0 THEN 0
               ELSE (goals * 90.0)/ minutes 
            END AS goals_per_90,

           CASE
               WHEN minutes =0 THEN 0
               ELSE (assists * 90.0)/ minutes
            END AS assists_per_90,
           CASE
               WHEN minutes =0 THEN 0
               ELSE (goals + assists)*90.0 / minutes
           END AS ga_per_90
           
        FROM players
        ORDER BY ga_per_90 DESC
    """)

    results=cursor.fetchall()

    conn.close()

 
    return results

def update_player_status(name, minutes, goals, assists):

    name=name.strip()

    if minutes <0:
        print("Minutes cannot be negative")
        return False
    elif goals <0:
        print("Goals cannot be negative")
        return False
    elif assists <0:
        print("Assists cannot be negative")
        return False
    elif name=="":
        print("Empty name is not accepted")
        return False
    
    conn = sqlite3.connect("football.db")
    cursor = conn.cursor()
    cursor.execute("""
    UPDATE players
    SET minutes = minutes + ?,
    goals = goals + ?,
    assists = assists + ?
    WHERE name = ?
    """, (minutes,goals,assists,name))
    if cursor.rowcount ==0:
        print("Player not found")
        conn.close()
        return False
    

    conn.commit()

    conn.close()
    return True

def delete_player(name):

    name=name.strip()

    conn=sqlite3.connect("football.db")

    cursor=conn.cursor()

    cursor.execute("""
    DELETE FROM players
    WHERE name = ?
    """, (name,))

    if cursor.rowcount == 0:
        print("Player not found")
        conn.close()
        return False

    conn.commit()

    conn.close()

    return True
    


if __name__ == "__main__":
    create_database()

    if not get_players():
        import_players("players.csv")

    print(get_players())
    print(filter_players("CM", 900))
    print(rank_players("CM", 900))
    print(find_top_assisters("CM", 900, 5))
    print(calculate_per_90())
    
    
    
