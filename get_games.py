


games = """
(1) Michigan vs. (16) UMBC/Howard
(1) Duke vs. (16) Siena
(2) Houston vs. (15) Idaho
(3) Illinois vs. (14) Penn
(3) Gonzaga vs. (14) Kennesaw State
(3) Michigan State vs. (14) North Dakota State
(4) Nebraska vs. (13) Troy
(4) Arkansas vs. (13) Hawai'i
(5) Vanderbilt vs. (12) McNeese
(5) Wisconsin vs. (12) High Point
(6) North Carolina vs. (11) VCU
(6) BYU vs. (11) Texas/NC State
(6) Louisville vs. (11) South Florida
(7) Saint Mary's vs. (10) Texas A&M
(8) Georgia vs. (9) Saint Louis
(8) Ohio State vs. (9) TCU
"""

games = games.split('\n')[1:-1]

for game in games:
    teams = game.split(' vs. ')
    
    print(f"{teams[0]} over {teams[1]}")
    print(f"{teams[1]} over {teams[0]}")


