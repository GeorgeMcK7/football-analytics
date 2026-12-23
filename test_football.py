from football import load_players,filter_players,calculate_per_90,rank_players

def run_tests():
    test_players = load_players("players.csv")
   
    position="CM"
    minutes=900
    metric="g+a_per_90"
    test_filtered=filter_players(test_players,position,minutes)
    test_results=calculate_per_90(test_filtered)
    test_rankings=rank_players(test_results,metric)
    assert len(test_players) == 8
    assert test_players["Bellingham"]["minutes"]==1800
    assert len(test_filtered) == 4
    assert "Gavi" not in test_filtered
    assert test_results["Bellingham"]["g+a_per_90"]==1.0
    assert list(test_rankings)[0]=="Bellingham"
    print("All tests passed!")

def test_invalid_players():
    players=load_players("invalid_players.csv")

    assert len(players) ==5
    assert "Pedri" not in players
    assert "Gavi" not in players
    assert "Rice" not in players
    assert "Palmer" not in players
    assert "" not in players
    assert "Foden" not in players
    assert "Mainoo" in players
    assert players["Rodri"]["minutes"]==0
    assert players["Bellingham"]["goals"]==12
    assert "Messi" not in players
    assert "Ronaldo" not in players
    assert "Neymar" in players
    assert players["Neymar"]["minutes"]==0
    print("All validation tests passed!")

    

if __name__=="__main__":
    run_tests()
    test_invalid_players()

