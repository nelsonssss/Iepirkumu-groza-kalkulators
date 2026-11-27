while True:
    # 1. Lietotāja datu ievade
    vards = input("Ievadi savu vārdu: ")
    print(f"Sveiks, {vards}!")

    precu_skaits_ievade = int(input("Cik preces vēlies iegādāties? "))

    # 2. Sarakstu izveide
    preces = []
    cenas = []

    for i in range(precu_skaits_ievade):
        nosaukums = input(f"Ievadi {i + 1}. preces nosaukumu: ")

        # Papilduzdevums 2: nepieļauj nulles vai negatīvas cenas ievadi
        cena = float(input("Ievadi cenu: "))
        while cena <= 0:
            print("Kļūda! Cenai jābūt lielākai par 0.")
            cena = float(input("Ievadi cenu vēlreiz: "))

        # Ja cena ir vesels skaitlis (piem., 2.0), ērtākai izvadei var atstāt float vai formatēt
        if cena.is_integer():
            cena = int(cena)

        preces.append(nosaukums)
        cenas.append(cena)

    # 3. Iepirkumu groza attēlošana
    print("=== TAVS IEPIRKUMU GROZS ===")
    for i in range(len(preces)):
        print(f"{i + 1}. {preces[i]} - {cenas[i]} EUR")

    # 4. Kopējās summas aprēķināšana
    kopsumma = 0
    for i in range(len(cenas)):
        kopsumma += cenas[i]

    print(f"Preču skaits: {len(preces)}")
    print(f"Kopējā summa: {kopsumma} EUR")

    # 5. Atlaides piemērošana
    if kopsumma < 20:
        atlaide_proc = 0
    elif kopsumma < 50:
        atlaide_proc = 5
    elif kopsumma < 100:
        atlaide_proc = 10
    else:
        atlaide_proc = 15

    ietaupijums = kopsumma * (atlaide_proc / 100)
    galacena = kopsumma - ietaupijums

    # Formatēšana, lai 25.0 rādītos kā 25, bet 1.25 kā 1.25
    if kopsumma == int(kopsumma):
        kopsumma_str = str(int(kopsumma))
    else:
        kopsumma_str = f"{kopsumma:.2f}".rstrip("0").rstrip(".")

    if ietaupijums == int(ietaupijums):
        ietaupijums_str = str(int(ietaupijums))
    else:
        ietaupijums_str = f"{ietaupijums:.2f}".rstrip("0").rstrip(".")

    if galacena == int(galacena):
        galacena_str = str(int(galacena))
    else:
        galacena_str = f"{galacena:.2f}".rstrip("0").rstrip(".")

    print(f"Atlaide: {atlaide_proc}%")
    print(f"Ietaupījums: {ietaupijums_str} EUR")
    print(f"Jāmaksā: {galacena_str} EUR")

    # Papilduzdevums 1: dārgākās preces noteikšana
    if len(cenas) > 0:
        dargaka_cena = cenas[0]
        dargaka_prece = preces[0]
        for i in range(1, len(cenas)):
            if cenas[i] > dargaka_cena:
                dargaka_cena = cenas[i]
                dargaka_prece = preces[i]
        print(f"Dārgākā prece: {dargaka_prece} ({dargaka_cena} EUR)")

    # 6. Apmaksas pārbaude
    pieejama_nauda = float(input("Ievadi pieejamo naudas summu: "))

    if pieejama_nauda > galacena:
        atlikums = pieejama_nauda - galacena
        if atlikums == int(atlikums):
            atlikums_str = str(int(atlikums))
        else:
            atlikums_str = f"{atlikums:.2f}".rstrip("0").rstrip(".")
        print(f"Pirkums veiksmīgs! Naudas atlikums: {atlikums_str} EUR")
    elif pieejama_nauda < galacena:
        trukst = galacena - pieejama_nauda
        if trukst == int(trukst):
            trukst_str = str(int(trukst))
        else:
            trukst_str = f"{trukst:.2f}".rstrip("0").rstrip(".")
        print(f"Naudas nepietiek! Trūkst vēl {trukst_str} EUR.")
    else:
        print("Pirkums veiksmīgs! Naudas summa precīzi atbilst gala cenai.")

    # Papilduzdevums 3: jauna iepirkšanās bez programmas aizvēršanas
    velreiz = input("Vai vēlies sākt jaunu iepirkšanos? (j/n): ").strip().lower()
    if velreiz != "j" and velreiz != "jā":
        print("Uz redzēšanos!")
        break