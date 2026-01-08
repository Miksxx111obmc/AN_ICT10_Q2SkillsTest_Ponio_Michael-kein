from js import document

def club_info(e):
    selectedclub = document.getElementById("clubPick").value

    clubdetails = [
        "Basketball Varsity\n" "Description: A sports club where students train and compete in basketball games.\n" "Meeting Time: Monday, 3:00 PM\n" "Location: Basketball Court\n" "Club Moderator: Sir Layug\n" "Number of Members: 20",
        "Communication Arts\n" "Description: Helps students improve speaking and communication skills.\n" "Meeting Time: Tuesday, 2:00 PM\n" "Location: Room 414\n" "Club Moderator: Sir Alegrid\n" "Number of Members: 15",
        "Glee Club\n" "Description: A club for students who enjoy singing and performing.\n" "Meeting Time: Friday, 3:00 PM\n" "Location: Music Room\n" "Club Moderator: Ms. Aguirre\n" "Number of Members: 30",
        "Band\n" "Description: Students learn instruments and perform during school events.\n" "Meeting Time: Thursday, 3:00 PM\n" "Location: Band Room\n" "Club Moderator: Sir Guballa\n" "Number of Members: 25",
        "COCC\n" "Description: Focuses on discipline, leadership, and teamwork.\n" "Meeting Time: Friday, 3:00 PM\n" "Location: Basketball Court\n" "Club Moderator: Sir Santos\n" "Number of Members: 6"
    ]

    if selectedclub == "basketball":
        document.getElementById("clubresult").innerText = clubdetails[0]
    elif selectedclub == "commarts":
        document.getElementById("clubresult").innerText = clubdetails[1]
    elif selectedclub == "glee":
        document.getElementById("clubresult").innerText = clubdetails[2]
    elif selectedclub == "band":
        document.getElementById("clubresult").innerText = clubdetails[3]
    elif selectedclub == "cocc":
        document.getElementById("clubresult").innerText = clubdetails[4]
