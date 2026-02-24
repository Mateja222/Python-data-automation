import os

def load_csv(file_path):        #This function is load file from  "data" folder.
    data_list = []
    try:
        with open(file_path, "r") as file:  
            first_line = True
            for line in file:
                if first_line:
                    first_line = False  
                    continue
                line = line.strip()
                parts = line.split(',')
                data_list.append(parts)
    except FileNotFoundError:
        print("File not found")
        return []
    return data_list


def count_rows(data):           #This function is count rows for report.
    return len(data)


def calculate_average_duration(data):   #This function is calculate average duration from csv file.
    if not data:
        return 0
    total = 0
    for row in data:
        total += int(row[2])
    return total / len(data)


def count_actions(data):                #This function is calculate actions for clearly look in report. 
    total_login = total_logout = total_download = 0
    for row in data:
        if row[1] == "login":
            total_login += 1
        elif row[1] == "logout":
            total_logout += 1
        elif row[1] == "download":
            total_download += 1
    return {
        "login": total_login,
        "logout": total_logout,
        "download": total_download
    }


def print_report(total_rows, avg_duration, actions): #This function is print report in terminal.
    print("--- REPORT ---")
    print("Total number of rows:", total_rows)
    print("Average duration:", avg_duration)
    print("\nTotal actions:")
    for action in actions:
        print(action, ":", actions[action])


def write_report(filename, total_rows, avg_duration, actions): #This function is write complete report in file in other folder.
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, "w") as f:  
        f.write("Total number of rows: " + str(total_rows) + "\n")
        f.write("Average duration: " + str(avg_duration) + "\n")
        f.write("Total actions:\n")
        for action in actions:
            f.write(action + " : " + str(actions[action]) + "\n")

if __name__ == "__main__":
    file_path = "data/input.csv"
    data = load_csv(file_path)

    total_rows = count_rows(data)
    avg_duration = calculate_average_duration(data)
    actions = count_actions(data)

    print_report(total_rows, avg_duration, actions)
    write_report("output/report.txt", total_rows, avg_duration, actions)