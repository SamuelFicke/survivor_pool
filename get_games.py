


games = """
(8) Ohio State vs. (9) TCU | 12:15 p.m. | CBS
(4) Nebraska vs. (13) Troy | 12:40 p.m. | truTV
(6) Louisville vs. (11) South Florida | 1:30 p.m. | TNT
(5) Wisconsin vs. (12) High Point | 1:50 p.m. | TBS
(1) Duke vs. (16) Siena | 2:50 p.m. | CBS
(5) Vanderbilt vs. (12) McNeese | 3:15 p.m. | truTV
(3) Michigan State vs. (14) North Dakota State | 4:05 p.m. | TNT
(4) Arkansas vs. (13) Hawai'i | 4:25 p.m. | TBS
(6) North Carolina vs. (11) VCU | 6:50 p.m. | TNT
(1) Michigan vs. (16) UMBC/Howard | 7:10 p.m. | CBS
(6) BYU vs. (11) Texas/NC State | 7:25 p.m. | TBS
(7) Saint Mary's vs. (10) Texas A&M | 7:35 p.m. | truTV
(3) Illinois vs. (14) Penn | 9:25 p.m. | TNT
(8) Georgia vs. (9) Saint Louis | 9:45 p.m. | CBS
(3) Gonzaga vs. (14) Kennesaw State | 10 p.m. | TNT
(2) Houston vs. (15) Idaho | 10:10 p.m. | truTV
"""

games = games.split('\n')[1:-1]

for game in games:
    game = game.split(' |')[0]
    teams = game.split(' vs. ')
    
    print(f"{teams[0]} over {teams[1]}")
    print(f"{teams[1]} over {teams[0]}")


