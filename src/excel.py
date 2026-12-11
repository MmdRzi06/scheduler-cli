
import openpyxl

workbook = openpyxl.load_workbook("input.xlsx")
sheet = workbook.active

for row in sheet.iter_rows(min_row=2, values_only=True):

    action = row[0]

    # Skip empty rows
    if action is None or str(action).strip() == "":
        continue

    # Normalize action input
    action = str(action).strip().upper()

    if action == "ADD ROOM":
        room_name = row[1]
        add_room(room_name)

    elif action == "REMOVE ROOM":
        room_name = row[1]
        remove_room(room_name)

    elif action == "FIND ROOM":
        room_name = row[1]
        find_room(room_name)

    elif action == "LIST ROOMS":
        list_rooms()

    elif action == "ADD RESERVATION":
        name = row[2]
        room_name = row[1]
        week_num = row[3]
        day = row[4]
        time_interval = row[8]
        add_reservation(name, room_name, week_num, day, time_interval)

    elif action == "REMOVE RESERVATION":
        room_name = row[1]
        week_num = row[3]
        day = row[4]
        time_interval = row[8]
        remove_reservation(room_name, week_num, day, time_interval)

    elif action == "ADD WEEKLY":
        room_name = row[1]
        day = row[4]
        time_interval = row[8]
        add_weekly(room_name, day, time_interval)

    elif action == "REMOVE NAME":
        reservation_name = row[6]
        remove_name(reservation_name)

    elif action == "REMOVE ID":
        reservation_id = row[5]
        remove_id(reservation_id)

    elif action == "LIST":
        room_name = row[1]
        List(room_name)

    elif action == "FIND ID":
        reservation_id = row[5]
        find_id(reservation_id)

    elif action == "FIND NAME":
        reservation_name = row[6]
        find_name(reservation_name)

    elif action == "CHECK":
        room_name = row[1]
        week_num = row[3]
        day = row[4]
        time_interval = row[8]
        check(room_name, week_num, day, time_interval)

    elif action == "FREE":
        room_name = row[1]
        week_num = row[3]
        day = row[4]
        time_interval = row[8]
        duration_free = row[7]
        free(room_name, week_num, day, time_interval, duration_free)

    elif action == "PEAK":
        peak()

    else:
        raise ValueError(f"Invalid action: {action}")

workbook.close()
