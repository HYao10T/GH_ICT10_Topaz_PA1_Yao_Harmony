from pyscript import display 


Glee  = {'Sky', 'Jalainie', 'Sang', 'Carl'}
check_glee = 'Sky' in Glee
check_glee2 = 'Sang' in Glee
display(Glee, target='output') # ALL STUDENTS IN GLEE CLUB

Comarts = {'AJ', 'Shino', 'Carl'}
check_comarts = 'AJ' in Comarts

display(Comarts, target='output') # ALL STUDENTS IN COMARTS
display(Glee | Comarts, target='output') # UNION

display(Comarts & Glee, target='output') # INTERSECTION: ONE STUDNET WHO BELONG TO BOTH CLUBS
display(check_glee, target='output') # ONLY IN GLEE CLUB
display(check_comarts, target='output') # ONLY IN COMARTS
display (check_glee2, target='output') # EXACTLY ONE STUDENT



