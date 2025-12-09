stats = [
    # GENERAL OFFENSIVE STATS
    ["off1",0,16],  #Games played
    ["off2",1,11],  #Total yards
    ["off3",0,17],  #Total yards per game
    ["off4",0,19],  #Total points
    ["off5",0,18],  #Total points per game
    ["off6",0,20],  #Total touchdowns
    #[],  I wanted to create a "Total Touchdowns Per Game" here
    ["off7",1,12],  #Total offensive plays

    # PASSING STATS
    ["pass1",0,0],  #Completion percentage
    ["pass2",0,1],  #Completions
    ["pass3",0,2],  #Interception percentage
    ["pass4",0,3],  #Interceptions
    ["pass5",0,4],  #Longest pass
    ["pass6",0,5],  #Net passing yards
    ["pass7",0,6],  #Net passing yards per game
    ["pass8",0,7],  #Passing attempts
    ["pass9",0,8],  #Passing touchdown percentage
    ["pass10",0,9],  #Passing touchdowns
    ["pass11",0,10],  #QB passer rating
    ["pass12",0,11],  #Total sacks
    ["pass13",0,12],  #Sack yards lost
    ["pass14",0,13],  #Yards per pass attempt
    ["pass15",0,14],  #Passing yards
    ["pass16",0,15],  #Passing fumbles lost
    ["pass17",0,21],  #Passing yards per game

    # RUSHING STATS
    ["rush1",1,0],  #Rushing attempts
    ["rush2",1,1],  #Rushing yards
    ["rush3",1,2],  #Yards per rush attempt
    ["rush4",1,3],  #Longest rush
    ["rush5",1,5],  #Rushing touchdowns
    ["rush6",1,6],  #Rushing yards per game

    # RECEIVING STATS
    ["rec1",2,0],  #Receptions
    ["rec2",2,1],  #Receiving targets
    ["rec3",2,2],  #Receiving yards
    ["rec4",2,4],  #Receiving touchdowns
    ["rec5",2,5],  #Longest reception
    ["rec6",2,7],  #Receiving yards per game
    ["rec7",2,13],  #Yards per reception

    # MISCELLANEOUS STATS
    ["misc1",3,0],  #First downs
    ["misc2",3,1],  #Rushing first downs
    ["misc3",3,2],  #Passing first downs
    ["misc4",3,3],  #Penalty first downs received-------------------------------
    ["misc5",3,4],  #Third down conversions
    ["misc6",3,5],  #Third down attempts
    ["misc7",3,6],  #Third down conversion percentage
    ["misc8",3,7],  #Fourth down conversions
    ["misc9",3,8],  #Fourth down attempts
    ["misc10",3,9],  #Fourth down conversion percentage
    ["misc11",3,10],  #Total penalties received----------------------------------
    ["misc12",3,11],  #Total penalty yards received------------------------------
    ["misc13",3,12],  #Possession time in seconds
    ["misc14",3,17],  #Total takeaways
    ["misc15",3,18],  #Total giveaways
    ["misc16",3,19],  #Turnover differential
    ["misc17",3,20],  #Fumbles lost

    # DEFENSIVE STATS (what the defense of the team in question did)
    ["def1",4,0],  #Solo tackles
    ["def2",4,1],  #Assist tackles
    ["def3",4,2],  #Total tackles
    ["def4",4,3],  #Sacks
    ["def5",4,4],  #Sack yards
    ["def6",4,6],  #Passes defended
    ["def7",4,7],  #Average interception return yards
    ["def8",4,8],  #Longest interception return
    ["def9",4,10],  #Kicks blocked
    ["def10",4,11],  #Tackles for loss

    # DEFENSIVE INTERCEPTION STATS (what the defense of the team in question did)
    ["dint1",5,0],  #Interceptions
    ["dint2",5,1],  #Interception yards
    ["dint3",5,2],  #Interception touchdowns

    # GENERAL STATS
    ["fum1",6,0],  #Fumbles
    ["fum2",6,1],  #Fumbles forced
    ["fum3",6,2],  #Fumbles recovered
    ["fum4",6,3],  #Fumbles recovered for touchdown

    # RETURNING STATS
    ["ret1",7,0],  #Kick returns
    ["ret2",7,1],  #Kick return yards
    ["ret3",7,2],  #Yards per kick return
    ["ret4",7,3],  #Longest kick return
    ["ret5",7,4],  #Kick return touchdowns
    ["ret6",7,5],  #Punt returns
    ["ret7",7,6],  #Punt return yards
    ["ret8",7,7],  #Yards per punt return
    ["ret9",7,8],  #Longest punt return
    ["ret10",7,9],  #Punt return touchdowns
    ["ret11",7,10],  #Punt return fair catches
    ["ret12",7,11],  #Kick return fumbles lost
    ["ret13",7,12],  #Punt return fumbles lost


    # KICKING STATS
    ["kick1",8,0],  #Field goals made
    ["kick2",8,1],  #Field goal attempts
    ["kick3",8,2],  #Field goal percentage
    ["kick4",8,3],  #Longest field goal made
    ["kick5",8,4],  #Field goal attempts (1-19 yds)
    ["kick6",8,5],  #Field goal attempts (20-29 yds)
    ["kick7",8,6],  #Field goal attempts (30-39 yds)
    ["kick8",8,7],  #Field goal attempts (40-49 yds)
    ["kick9",8,8],  #Field goal attempts (50+ yds)
    ["kick10",8,9],  #Extra points made
    ["kick11",8,10],  #Extra point attempts
    ["kick12",8,11],  #Extra point percentage
    ["kick13",8,12],  #Field goals made (1-19 yds)
    ["kick14",8,13],  #Field goals made (20-29 yds)
    ["kick15",8,14],  #Field goals made (30-39 yds)
    ["kick16",8,15],  #Field goals made (40-49 yds)
    ["kick17",8,16],  #Field goals made (50+ yds)
    ["kick18",8,17],  #Total kicking points
    ["kick19",8,19],  #Touchback percentage
    ["kick20",8,20],  #Yards per kickoff return
    ["kick21",8,21],  #Kickoff return yards
    ["kick22",8,22],  #Kickoff returns


    # PUNTING STATS
    ["punt1",9,0],  #Punts
    ["punt2",9,1],  #Punt yards
    ["punt3",9,2],  #Longest punt
    ["punt4",9,3],  #Gross average punt yards
    ["punt5",9,4],  #Net average punt yards
    ["punt6",9,5],  #Punts blocked
    ["punt7",9,6],  #Punts inside 20-yard line
    ["punt8",9,7],  #Kickoffs resulting in touchbacks---------------------
    ["punt9",9,8],  #Fair catches-----------------------------------------
    ["punt10",9,9],  #Punt returns
    ["punt11",9,10],  #Punt return yards
    ["punt12",9,11],  #Yards per punt return

    # SCORING STATS
    ["scor1",10,0],  #Rushing touchdowns
    ["scor2",10,1],  #Receiving touchdowns
    ["scor3",10,2],  #Return touchdowns
    ["scor4",10,3],  #Total touchdowns
    ["scor5",10,4],  #Field goals made
    ["scor6",10,5],  #Extra points made
    ["scor7",10,6],  #Total 2-point conversions
    ["scor8",10,7],  #Total points
    ["scor9",10,8],  #Points per game



    # OPPONENT PASSING STATS


    # OPPONENT RUSHING STATS


    # OPPONENT RECEIVING STATS


    # OPPONENT GENERAL STATS


    # OPPONENT SCORING STATS
]





