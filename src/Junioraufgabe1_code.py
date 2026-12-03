def readfile(path):
    """
    Reads the input file and populates the global variables n and table.
    Parameters:
        path (str): The path to the input file.
    Returns:
        int: 1 if an error occurred.
        tuple: A tuple containing the number of entries (int) and the list of entries (list of lists).
            
    Notes:
        The input file should be a txt file in a 5*n space-separated format.
        The first line contains the integer n, the number of entries.
    """

    table = []

    try:    
        with open(path, 'r') as file:
            n = int(file.readline().strip())
            for i in range(n):
                table.append(file.readline().strip().split(' ')) 
        return n, table

    except Exception as e:
        print(f"Error: {e}")
        return 1
    
def checkforerrors(case):
    """
    Checks for errors in a given entry.
    Parameters:
        list case: A list containing [Class, Day, StartHour, EndHour, NumberOfChildren].
    Returns:
        int: 1 if an error is found, otherwise None.
    """

    if case[1] not in ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag"]:
        print(f"Fehler: Ungültiger Wochentag '{case[1]}'")
        return 1
    
    if not (0 <= int(case[2]) < 24) or not (0 < int(case[3]) <= 24) or int(case[2]) >= int(case[3]):
        print(f"Fehler: Ungültige Uhrzeiten '{case[2]}' bis '{case[3]}'")
        return 1
    
    if int(case[4]) < 0:
        print(f"Fehler: Ungültige Anzahl von Kindern '{case[4]}'")
        return 1

def calculatemax(n, table):
    """
    Calculates the day and hour with the maximum number of children in the pool.
    Parameters:
        int n: The number of entries.
        list table: The list of entries, where each entry is a list containing [Class, Day, StartHour, EndHour, NumberOfChildren].
    Returns:
        tuple: A tuple containing the day (str), maximum size (int), and list of hours (list of int).
        int: 1 if an error occurred.
    """

    days=["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag"] 
    maxsize = 0
    maxhour = [] 
    maxday = 0
    tsize = [[0 for _ in range(24)] for _ in range(5)]
    compminhour = min(int(tmp[2]) for tmp in table)
    compmaxhour = max(int(tmp[3]) for tmp in table)

    for i in range(n): 
        cday = 0 

        if checkforerrors(table[i]) == 1: 
            return 1
        
        for j in days: 
            if table[i][1] == j: 
                for k in range(compminhour, compmaxhour): 
                    if int(table[i][2]) <= k and int(table[i][3]) > k:
                        tsize[cday][k] += int(table[i][4]) 

            cday += 1

    for i in range(5):
        for j in range(24):
            if tsize[i][j] > maxsize:
                maxsize = tsize[i][j]
                maxday = i
                maxhour = [j]
            elif tsize[i][j] == maxsize: 
                maxhour.append(j) 

    return days[maxday], maxsize, maxhour

def main():

    path = input("Geben Sie den Pfad zur Datei ein: ") 
    tmp = readfile(path)

    if tmp == 1: 
        print("Fehler beim Lesen der Datei.")
        return
    
    day,maxsize,maxhour=calculatemax(tmp[0], tmp[1]) 

    if len(maxhour) > 1: 
        print(f"Der Tag mit den meisten Kindern ist der {day} von {maxhour[0]} bis {maxhour[-1] + 1} Uhr mit {maxsize} Kindern.") 
    else:
        print(f"Der Tag mit den meisten Kindern ist der {day} um {maxhour[0]} Uhr mit {maxsize} Kindern.") 

if __name__ == "__main__":
    main() 