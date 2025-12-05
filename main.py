# School Clubs Dictionary
clubs = {
    "Marching Band": {
        "description": "A musical performance group for marching and concerts.",
        "meeting_time": "Tuesday & Wednesday, 3:00–4:30 PM",
        "location": "Band Room",
        "advisor": "Mr. Emilio Alumno",
        "members": 35
    },
    "Glee Club": {
        "description": "A singing club for students who enjoy vocal performance.",
        "meeting_time": "Monday, 3:00–5:00 PM",
        "location": "High School Music Room",
        "advisor": "Mr. Denver Martin",
        "members": 28
    },
    "Dance Club": {
        "description": "A group that practices modern, hip-hop, and contemporary dance.",
        "meeting_time": "Tuesday, 3:00–5:00 PM",
        "location": "Teatro Preciosa",
        "advisor": "Mr. Alfred Cases",
        "members": 40
    },
    "Math Club": {
        "description": "A club for students who enjoy problem-solving and competitions.",
        "meeting_time": "Monday, 2:30–3:00 PM",
        "location": "Room 404",
        "advisor": "Mr. Nicole Gabuya",
        "members": 25
    },
    "Science Club": {
        "description": "Exploring science through experiments and activities.",
        "meeting_time": "Tuesday, 3:00–4:00 PM",
        "location": "Room 404",
        "advisor": "Ms. Jameelyn Maramag",
        "members": 32
    },
    "Communication Arts Club": {
        "description": "Public speaking, broadcasting, and creative writing.",
        "meeting_time": "Wed & Fri, 3:00–4:00 PM",
        "location": "Room 406",
        "advisor": "Ms. Yannis Fernandez",
        "members": 22
    },
    "COCC": {
        "description": "Cadet officers and leadership training group.",
        "meeting_time": "Wednesday, 2:30–4:30 PM",
        "location": "Quadrangle / Teatro Preciosa",
        "advisor": "SSgt. Jemima David PA (Res)",
        "members": 50
    },
    "Social Studies Club": {
        "description": "Exploring history, cultures, and current events.",
        "meeting_time": "Tuesday, 3:00–4:00 PM",
        "location": "Room 405",
        "advisor": "Mr. Adrian Ruiz",
        "members": 18
    },
    "Volleyball Varsity": {
        "description": "Training for the school’s competitive volleyball team.",
        "meeting_time": "Wednesday, 3:00–4:00 PM",
        "location": "Gym",
        "advisor": "Mr. Adrian Ruiz",
        "members": 20
    },
    "Basketball Varsity": {
        "description": "Training for basketball competitions.",
        "meeting_time": "Thursday, 3:00–4:00 PM",
        "location": "Gym",
        "advisor": "Mr. Adrian Ruiz",
        "members": 22
    }
}

def show_club_info(club_name):
    if club_name in clubs:
        info = clubs[club_name]
        print(f"\n{club_name}")
        print(f"Description: {info['description']}")
        print(f"Meeting Time: {info['meeting_time']}")
        print(f"Location: {info['location']}")
        print(f"Advisor: {info['advisor']}")
        print(f"Number of Members: {info['members']}")
    else:
        print("Club not found.")

# Example:
# show_club_info("Basketball Varsity")
