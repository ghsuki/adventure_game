# wite a python data structure to hold different locations in an adventure game
# Define the data structure to hold locations, areas, and boxes with hidden treasures

locations_details = {
    "Dense Forest": {
        "Ancient Oak Tree": {
            "Box1": 0, # Number 0 indicates Box1 has NO hidden treasure initially
            "Box2": 0     
            },
        "Mysterious Hut": {
            "Box1": 0,
            "Box2": 1  # Number 1 indicates Box2 has a hidden treasure initially
        },
        "Hidden Waterfall": {
            "Box1": 0,
            "Box2": 0
        }
},

    "Dark Cave": {
        "Echoing Chamber": {
            "Box1": 0,  # Number 0 indicates Box1 has NO hidden treasure initially
            "Box2": 1  # Number 1 indicates Box2 has a hidden treasure initially
        },
        "Underground Lake": {
            "Box1": 0,
            "Box2": 0
        },
        "Crystal Formation": {
            "Box1": 0,
            "Box2": 0
        }
    }
}

# Define the function start_game() to display the game introduction
def start_game():
    print("\nWELCOME TO THE ADVENTURE GAME !")
    adventurer_name = input("\nHello Adventurer! What is your name?\n")
    print(f"Hello, {adventurer_name}! Explore different locations and uncover hidden treasures.")

    while True:
        print("Your journey begins now. Good luck, adventurer!\n")
        i=1
        for location in locations_details.keys():
            print(f"{i}-{location}")
            i+=1
        choice = input("Choose a location to start your adventure (1 for Dense Forest / 2 for Dark Cave):\n")
        if choice == "1":
            choose_path("Dense Forest", adventurer_name)
        elif choice == "2":
            choose_path("Dark Cave", adventurer_name)
        bContinue_choice = input("\nDo you want to continue your adventure? (y/n): ")
        if bContinue_choice.lower() != "y":
            break
        else:
            continue
        

#define the choose_path function
def choose_path(location_key, adventurer_name):  #location_key is either "Dense Forest" or "Dark Cave"
    areas = ["0-index location: Not used"]
    boxes = ["0-index box: Not used"]
    print(f"You have entered the {location_key}, {adventurer_name} !\n")
    print(f"\nYou have the following areas to Explore, {adventurer_name}:")
    i=1
    for area in locations_details[location_key]:      
        print(f"{i}- {area}")
        areas.append(area)
        i+=1
    area_choice=int(input(f"\nChoose an area to explore further:\n"))
    print(f"You have entered the {areas[area_choice]}.")
    i=1
    for box in locations_details[location_key][areas[area_choice]]:
        print(f"{i}- {box}")
        boxes.append(box)
        i+=1
    box_choice=int(input("Choose a box to open.\n"))
    if locations_details[location_key][areas[area_choice]][boxes[box_choice]] == 1:
        print(f"Well Done! You found a hidden treasure in {boxes[box_choice]}, {adventurer_name} ! ")
        locations_details[location_key][areas[area_choice]][boxes[box_choice]] = 0
    else:
        print(f"{boxes[box_choice]} is empty. Better luck next time, {adventurer_name}!")
        locations_details[location_key][areas[area_choice]][boxes[box_choice]] = 1
    
 # Defined the cave_path function originally, but not used any more in the main code. Kept for reference. 
 # Generalised code is used in choose_path function above
def cave_path(location_key):
    print(f"You have entered the {location_key}.")
    print("Explore the following areas:")
    i=1
    for area in locations_details[location_key]:
        print(f"{i} - {area}")
        i+=1
    area_choice=input("Choose an area to explore further.\n")
    if area_choice == "1":
        print("You have entered the Echoing Chamber.")
        #print("Explore the following areas:")
        i=1
        for box in locations_details[location_key]["Echoing Chamber"]:
            print(f"{i} - {box}")
            i+=1
        box_choice=input("Choose a box to open.\n")
        if box_choice == "1":
            if locations_details[location_key]["Echoing Chamber"]["Box1"] == 1:
                print("GREAT ! You found a hidden treasure in Box1 !! ")
                locations_details[location_key]["Echoing Chamber"]["Box1"] = 0
            else:
                print("Box1 is empty. Better luck next time.")
                locations_details[location_key]["Echoing Chamber"]["Box1"] = 1
        elif box_choice == "2":
            if locations_details[location_key]["Echoing Chamber"]["Box2"] == 1:
                print("GREAT ! You found a hidden treasure in Box2!")
                locations_details[location_key]["Echoing Chamber"]["Box2"] = 0
            else:
                print("Box2 is already opened and empty.")
                locations_details[location_key]["Echoing Chamber"]["Box2"] = 1
    elif area_choice == "2":
        print("You have entered the Underground Lake.")
        #print("Explore the following areas:")
        i=1
        for box in locations_details[location_key]["Underground Lake"]:
            print(f"{i} - {box}")
            i+=1
        box_choice=input("Choose a box to open.\n")
        if box_choice == "1":
            if locations_details[location_key]["Underground Lake"]["Box1"] == 1:
                print("GREAT ! You found a hidden treasure in Box1 !! ")
                locations_details[location_key]["Underground Lake"]["Box1"] = 0
            else:
                print("Box1 is empty. Better luck next time.")
                locations_details[location_key]["Underground Lake"]["Box1"] = 1
        elif box_choice == "2":
            if locations_details[location_key]["Underground Lake"]["Box2"] == 1:
                print("GREAT ! You found a hidden treasure in Box2!")
                locations_details[location_key]["Underground Lake"]["Box2"] = 0
            else:
                print("Box2 is already opened and empty.")
                locations_details[location_key]["Underground Lake"]["Box2"] = 1
    elif area_choice == "3":
        print("You have entered the Crystal Formation.")
        #print("Explore the following areas:")
        i=1
        for box in locations_details[location_key]["Crystal Formation"]:
            print(f"{i} - {box}")
            i+=1
        box_choice=input("Choose a box to open.\n")
        if box_choice == "1":
            if locations_details[location_key]["Crystal Formation"]["Box1"] == 1:
                print("GREAT ! You found a hidden treasure in Box1 !! ")
                locations_details[location_key]["Crystal Formation"]["Box1"] = 0
            else:
                print("Box1 is empty. Better luck next time.")
                locations_details[location_key]["Crystal Formation"]["Box1"] = 1
        elif box_choice == "2":
            if locations_details[location_key]["Crystal Formation"]["Box2"] == 1:
                print("GREAT ! You found a hidden treasure in Box2!")
                locations_details[location_key]["Crystal Formation"]["Box2"] = 0
            else:
                print("Box2 is already opened and empty.")
                locations_details[location_key]["Crystal Formation"]["Box2"] = 1

start_game()

