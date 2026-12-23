import csv


def load_players(filename):
    with open (filename, "r") as file:
        reader= csv.DictReader(file)
        players={}
    
        for row in reader:
            try:

                name=row["name"].strip()
                if name =="":
                    raise ValueError("No name found")

                position=row["position"].strip()
                if position=="":
                    raise ValueError("Position is empty")

                minutes=int(row["minutes"])
                if minutes < 0:
                    raise ValueError("Minutes cannot be negative")
    

                goals=int(row["goals"])
                if goals <0:
                    raise ValueError("Goals cannot be negative")

                assists=int(row["assists"])
                if assists <0:
                    raise ValueError("Assists cannot be negative")
                if minutes==0:
                    if goals>0 or assists>0:
                        raise ValueError("Goals or Assists arent possible without minutes played!")
               

                players[name]={}
                players[name]["position"] =position
                players[name]["minutes"]=minutes
                players[name]["goals"]=goals
                players[name]["assists"]=assists
                
            except ValueError as e:
                print(f"Warning: Invalid statistics for {name}. Player skipped. Reason: {e}")
        
            
        return players

def filter_players(players, position, min_minutes):
    eligible_players={}
    for player,stats in players.items():
        if stats["position"]==position and stats["minutes"]>=min_minutes:
            eligible_players[player]=stats
    return eligible_players



def calculate_per_90(eligible_players):
    per_90={}

    for player,stats in eligible_players.items():
        per_90[player]={}

        if stats["minutes"]==0:
            per_90[player]["goals_per_90"]=0
            per_90[player]["assists_per_90"]=0
            per_90[player]["g+a_per_90"]=0

        else:
            per_90[player]["goals_per_90"]=round((stats["goals"]/stats["minutes"])*90,2)
            per_90[player]["assists_per_90"]=round((stats["assists"]/stats["minutes"])*90,2)
            per_90[player]["g+a_per_90"]=round((stats["goals"]+stats["assists"])/stats["minutes"]*90,2)

    return per_90

def rank_players(results,metric):
    placement={}
    finished={}

    for player,stats in results.items():
        placement[player]=stats[metric]

    ranks=sorted(placement,key=placement.get,reverse=True)



    for player in ranks:
        finished[player]=placement[player]
        
    return finished

def display_results(rankings, results):
    print(f"{'Rank':<6}{'Player':<15}{'G/90':>8}{'A/90':>8}{'G+A/90':>8}") 
    for rank,player in enumerate(rankings,start=1):
        print (f"{rank:<6}{player:<15}{results[player]["goals_per_90"]:>8.2f}{results[player]["assists_per_90"]:>8.2f}{results[player]["g+a_per_90"]:>8.2f}")
    
def export_results(rankings, results):
    with open("rankings.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Rank","Player","G/90","A/90","G+A/90"])
        for rank,player in enumerate(rankings,start=1):
            writer.writerow([rank,player,results[player]["goals_per_90"],results[player]["assists_per_90"],results[player]["g+a_per_90"]])
        print("Export was successful")

def main():
    position=input("Enter position:").upper()
    while position not in["CM","CDM","CAM","RW"]:
        print("Invalid position, Please try again")
        position=input("Enter position:").upper()


    while True:
        try:
            minutes=int (input("Enter minimum minutes:"))
            if minutes<0:
                print("Please enter a valid number.")
            elif minutes>=0:
                break
        except ValueError:
            print("Please enter a valid number.")
     


    print("Select ranking metric:")
    print("1. Goals per 90")
    print("2. Assists per 90")
    print("3. Goals + assists per 90")

    choice=input("Enter choice, 1,2 or 3")


    while choice not in ["1","2","3"]:
        print("Your choice is invalid please choose 1,2 or 3")
        choice=input("Enter choice,1,2 or 3 again please:")

    if choice =="1":
        metric= "goals_per_90"
    elif choice =="2":
        metric= "assists_per_90"
    elif choice =="3":
        metric= "g+a_per_90"


    try:
        players = load_players("players.csv")
    except FileNotFoundError:
        print("Error: players.csv could not be found.")
        print("Please check that the file exists.")
        raise SystemExit
    
    filtered=filter_players(players,position,minutes)

    if not filtered:
        print("No players match your criteria")
        return

    results=calculate_per_90(filtered)
    rankings=rank_players(results,metric)
    display_results(rankings,results)
    

    export=input("Would you like to export (y/n)").lower()
    while export not in["y","n"]:
        export=input("Your input is invalid please try again").lower()
    
        
        



    if export=="y":
        export_results(rankings, results)
        
    elif export=="n":
        print("Export not completed")
    
            
    

if __name__ == "__main__":
     main()






