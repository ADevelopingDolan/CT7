def main():
    room_number = {
        "CSC101" : "3004",
        "CSC102" : "4501",
        "CSC103" : "6755",
        "NET110" : "1244",
        "COM241" : "1411"
    }
    instructors = {
        "CSC101" : "Haynes",
        "CSC102" : "Alvarado",
        "CSC103" : "Rich",
        "NET110" : "Burke",
        "COM241" : "Lee"
    }
    meeting_time = {
        "CSC101" : "8:00 am",
        "CSC102" : "9:00 am",
        "CSC103" : "10:00 am",
        "NET110" : "11:00 am",
        "COM241" : "1:00 pm"
    }
    while True:
        course = input("Enter the course number: ")
        if course in room_number:
            break
        else:
            print("That course number is not implimented, try again: ")
    print("Room Number: " + room_number[course])
    print("Instructor: " + instructors[course])
    print("Meeting Time: " + meeting_time[course])
    
    rerun = input("Enter another course number? (Y/N)")
    if rerun == "Y" or rerun == "y":
        print("Rerunning!")
        main()
        exit()
    if rerun == "N" or rerun == "n":
        print("Closing!")
        exit()
    else:
        print("Invalid input, closing regardless!")
        exit()


if __name__ == "__main__":
    main()