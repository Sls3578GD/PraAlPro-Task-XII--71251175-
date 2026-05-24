Games = {
    "Soul Knight",
    "Soul Knight : Prequel",
    "Stella Sora",
    "Bloons TD 6",
    "Stick War : Legacy",
    "Chess",
    "Wordle"
}
Education = {
    "Ruangguru",
    "Duolingo",
    "Chess",
    "Google Classroom",
    "Wordle"
}
Social = {
    "Instagram",
    "WhatsApp",
    "Facebook",
    "Bluesky",
    "Telegram",
    "Duolingo"
}

All_App = Games | Education | Social
One_Result = []

for app in All_App:
    jumlah = 0

    if app in Games:
        jumlah += 1
    if app in Education:
        jumlah += 1
    if app in Social:
        jumlah += 1
    if jumlah == 1:
        One_Result.append(app)

print("The Application That Shown On A Single Category :")
for app in One_Result:
    print("-", app)
n = int(input("\nInsert Category Amount (n): "))

if n > 2:
    Two_Result = []

    for app in All_App:
        jumlah = 0

        if app in Games:
            jumlah += 1
        if app in Education:
            jumlah += 1
        if app in Social:
            jumlah += 1
        if jumlah == 2:
            Two_Result.append(app)

    print("\nThe Application That Shown On Multiple Category:")
    for app in Two_Result:
        print("-", app)
else:
    print("\nError!! n-Value Need To Inputted Higher Than 2! ")