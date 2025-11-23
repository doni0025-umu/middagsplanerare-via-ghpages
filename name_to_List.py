import os

# Directory ensuring
current_file_directory = os.path.dirname(os.path.abspath(__file__))
os.chdir(current_file_directory)
print("Current Working Directory:", os.getcwd())

with open('firstnames.txt', 'r') as firstNamesFILE:
    with open('lastnames.txt', 'r') as lastNamesFILE:
        firstNamesLIST = firstNamesFILE.readlines()
        finalFirstNames = []
        for i in firstNamesLIST:
            finalFirstNames.append(i.strip('\n'))

        lastNamesLIST = lastNamesFILE.readlines()
        finalLastNames = []
        for i in lastNamesLIST:
            finalLastNames.append(i.strip('\n').title())

office = ["MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur", "MIT", "KBC", "Fysik", "Biologi", "Natur" ]

