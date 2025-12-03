from pyscript import display
import js
#linking the id of html to py enhanced and/or improved by ChatGPT or Copilot
Math_club = {
    'Name' : 'Math Club',
    'Description' : 'We are a club that gives students the chance to show and further enhance their skills in Math through local and international competitions',
    'Meeting Time' : 'Every Monday from 2:30PM to 4:30PM',
    'Location' : 'Room 250, Fr. Roque Ruano Building',
    'Club Moderator' : 'Mr. Robin Ferma',
    'Number of Members' : '25 members',
    'Category' : 'Academic'
    }

Vball_varsity = {
    'Name' : 'Volleyball Varsity Team',
    'Description' : 'We, the Golden Spikers, fight and represent the school by playing our heart out for everyone. #GoUSTE #LabanparasaUSTE',
    'Meeting Time' : 'Every Thursday and Friday from 4:00PM to 7:00PM', 
    'Location' : 'UST Quadricentral Pavilion',
    'Club Moderator' : 'Coach Kung Fu Reyes',
    'Number of Members' : '18 members',
    'Category' : 'Varsity Team'
        }

Com_arts = {
    'Name' : 'Communication Arts Club',
    'Description' : 'The Communication Arts Club is a group that enhances and showcases the creativity of students in writing and performing arts.',
    'Meeting Time' : 'Every Monday from 2:00PM to 5:00PM',
    'Location' : 'Room 130, St. Raymund De Peñafort Building',
    'Club Moderator' : 'Mr. Roman Loreto',
    'Number of Members' : '41 members',
    'Category' : 'Academic'
}


Soc_sci = {
    'Name' : 'Social Science Club',
    'Description' : 'We enlighten students through our vocal discussions about the different branches of Social Science and the social issues faced by our country today.',
    'Meeting Time' : 'Every Friday from 2:15PM to 4:30PM',
    'Location' : 'Room 130, St. Raymund De Peñafort Building',
    'Club Moderator' : 'Ms. Neena Libramonte',
    'Number of Members' : '19 members',
    'Category' : 'Academic'
}

Dead_poets = {
    'Name' : 'Dead Poets Society',
    'Description' : 'Inspired by the movie with the same name, The Dead Poets Society makes students feel alive through the beauty of poetry and literature.',
    'Meeting Time' : 'Every Wednesday from 3:00PM to 5:00PM',
    'Location' : 'Room 2304, St. Giorgio Frassati Building',
    'Club Moderator' : 'Mr. John Keating',
    'Number of Members' : '17 members',
    'Category' : 'Special'
}

Dance_club = {
    'Name' : 'Dance Club',
    'Description' : 'The Dance Club showcases the talents of our students through various dance performances. We also aim to let the students partake in these activities to express themselves and relieve their worries through dance.',
    'Meeting Time' : 'Every Tuesday from 3:00PM to 7:00PM',
    'Location' : 'Room 129, St. Martin De Porres Building',
    'Club Moderator' : 'Mr. Akihiro Martutani',
    'Number of Members' : '45 members',
    'Category' : 'Special'
}

Clubs = {
    'Math_club' : Math_club,
    'Vball_varsity' : Vball_varsity,
    'Com_arts' : Com_arts,
    'Soc_sci' : Soc_sci,
    'Dead_poets' : Dead_poets,
    'Dance_club' : Dance_club
}

def show_info(*args):
    menu = js.document.getElementById("menu")
    selected_id = menu.value

    if selected_id == "":
        display("Please select a club", target='output')
        return
    
    club = Clubs[selected_id]

    info = f"<div><p>{club["Name"]}</p></div>" \
           f"<div> <p>{club["Description"]}</p></div>" \
            f"<div><p> {club["Meeting Time"]}</p> </div>" \
           f"<div> {club["Location"]} </div>" \
            f"<div> {club["Club Moderator"]} </div>" \
            f"<div> {str(club["Number of Members"])} </div>" \
            f"<div> {club["Category"]} </div>"
    

    display(info, target='output')