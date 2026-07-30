import csv
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime

# Deluppgift 2: Funktioner från deluppgift 1 i ordning.
# Skriv din kod här:

# -Läs in en CSV-fil till en 2D-lista
def read_file(filnamn):
    """Öppnar en semikolonavgränsad CSV-fil och returnerar hela innehållet
    som en tvådimensionell lista – en lista av rader, där varje rad i sin
    tur är en lista av kolumnvärden (strängar)."""

    alla_rader = []

    with open(filnamn, encoding="UTF-8") as oppnad_fil:
        csv_lasare = csv.reader(oppnad_fil, delimiter=";")

        for enskild_rad in csv_lasare:
            # Vi hoppar över eventuella tomma rader i slutet av filen
            if enskild_rad:
                alla_rader.append(enskild_rad)

    return alla_rader

# Deluppgift 3: Funktioner från deluppgift 2 i ordning.
# Skriv din kod här:

# –Antal bilar per gällande hastighet
def antal_bilar(kamera_data):
    """Räknar hur många fordon som passerat vid varje gällande hastighet,
    skriver ut resultatet i text och visar ett stapeldiagram."""

    # Räkna antalet rader per gällande hastighet (rad 0 är rubriken, vi hoppar över den)
    antal_per_hastighet = {}
    for kamera_rad in kamera_data[1:]:
        gallande_hastighet = int(kamera_rad[1])
        if gallande_hastighet in antal_per_hastighet:
            antal_per_hastighet[gallande_hastighet] += 1
        else:
            antal_per_hastighet[gallande_hastighet] = 1

    # Skriv ut antal mätningar per hastighet i stigande ordning
    totalt_antal_bilar = 0
    for hastighet in sorted(antal_per_hastighet):
        antal_matningar = antal_per_hastighet[hastighet]
        print(f"Det finns {antal_matningar} mätningar där gällande hastighet är {hastighet} km/h")
        totalt_antal_bilar += antal_matningar

    print("-" * 60)
    print(f"Totalt passerade {totalt_antal_bilar} bilar.")

    # Bygg x- och y-listor för stapeldiagrammet
    hastigheter_x = sorted(antal_per_hastighet.keys())
    antal_bilar_y = [antal_per_hastighet[h] for h in hastigheter_x]

    # Rita stapeldiagrammet
    plt.figure()
    plt.bar(hastigheter_x, antal_bilar_y)
    plt.title("Antal fordon för varje gällande hastighet")
    plt.xlabel("Gällande hastighet")
    plt.ylabel("Antal passerande fordon")
    plt.xticks(hastigheter_x)
    plt.tight_layout()
    plt.show()

# Deluppgift 4: Funktioner från deluppgift 3 i ordning.
# Skriv din kod här:

# -Antal kameror per kommun
def antal_kameror(plats_data):
    """Räknar antalet kameror per kommun, sorterar resultatet alfabetiskt
    och skriver ut en tabell med en totalsumma i slutet."""

    # Räkna hur många rader (= kameror) som finns per kommun
    antal_kameror_per_kommun = {}
    for plats_rad in plats_data[1:]:
        kommunnamn = plats_rad[3]
        if kommunnamn in antal_kameror_per_kommun:
            antal_kameror_per_kommun[kommunnamn] += 1
        else:
            antal_kameror_per_kommun[kommunnamn] = 1

    # Skriv ut tabellhuvud
    print(f"{'Kommun':<20} {'Antal kameror':>13}")
    print("-" * 34)

    # Skriv ut varje kommun i bokstavsordning
    totalt_antal_kameror = 0
    for kommunnamn in sorted(antal_kameror_per_kommun):
        antal = antal_kameror_per_kommun[kommunnamn]
        print(f"{kommunnamn:<20} {antal:>13}")
        totalt_antal_kameror += antal

    print("-" * 34)
    print(f"Det finns totalt {totalt_antal_kameror} kameror.")

# Deluppgift 5: Funktioner från deluppgift 4 i ordning.
# Skriv din kod här:

# –Plocka ut fordon som kört för fort
def hastighetplus(kamera_data):
    """Frågar användaren om en procentsats och plockar sedan ut alla
    kamerarader där uppmätt hastighet överstiger gällande hastighet med
    mer än angiven procentsats. Returnerar listan och procentsatsen."""

    print("Söker ut alla poster där den procentuella hastighetsöverträdelsen")
    print("överskrider gällande hastighet med mer än vald %-sats.")
    grans_procent = int(input("Med hur många % skall hastigheten överskrida hastighetsbegränsningen för att visas? "))

    # Filtrera ut rader där överskridningen (i procent) är större än gränsen
    fordon_over_grans = []
    for kamera_rad in kamera_data[1:]:
        gallande_hastighet  = int(kamera_rad[1])
        uppmatt_hastighet   = int(kamera_rad[2])
        overskridning_procent = ((uppmatt_hastighet - gallande_hastighet) / gallande_hastighet) * 100
        if overskridning_procent > grans_procent:
            fordon_over_grans.append(kamera_rad)

    # Sortera listan efter klockslag (Tid ligger på index 4)
    fordon_over_grans.sort(key=lambda rad: rad[4])

    # Skriv ut hur många överträdelser som hittades
    antal_overtradelser = len(fordon_over_grans)
    print(f"\nDet var {antal_overtradelser} överträdelser som var mer än {grans_procent}% över gällande hastighet.")

    # Skriv ut tabellhuvud och sedan en rad per överträdelse
    print(f"\n{'Tid':<10} {'MätplatsID':<12} {'Gällande Hastighet':>18} {'Hastighet':>12} {'Datum':>12}")
    print("-" * 71)
    for kamera_rad in fordon_over_grans:
        # Kolumnordning i kamera_data: MätplatsID[0], Gäll.hast[1], Hast[2], Datum[3], Tid[4]
        print(f"{kamera_rad[4]:<10} {kamera_rad[0]:<12} {kamera_rad[1]:>18} {kamera_rad[2]:>12} {kamera_rad[3]:>12}")

    return fordon_over_grans, grans_procent

def hastighetplusdiagram(fordon_over_grans, grans_procent):
    """Ritar ett horisontellt stapeldiagram utifrån överträdelselistan.
    Den svarta delen av stapeln visar tillåten hastighet och den gröna
    delen visar hur mycket fordonet körde över gränsen."""

    # Plocka ut de värden vi behöver från varje rad i överträdelselistan
    klockslag_lista        = [rad[4]       for rad in fordon_over_grans]
    gallande_hast_lista    = [int(rad[1])  for rad in fordon_over_grans]
    uppmatt_hast_lista     = [int(rad[2])  for rad in fordon_over_grans]

    # Beräkna hur många km/h varje fordon körde över gränsen
    over_gransen_lista = [uppmatt - gallande
                          for uppmatt, gallande
                          in zip(uppmatt_hast_lista, gallande_hast_lista)]

    plt.figure(figsize=(10, 7))
    plt.title(f"Tidpunkter där gällande hastighet överskridits med mer än {grans_procent}%")

    # Svart stapel = den tillåtna hastigheten
    plt.barh(klockslag_lista, gallande_hast_lista, color="black", label="Gällande hastighet")
    # Grön stapel staplas ovanpå och visar överskridningen
    plt.barh(klockslag_lista, over_gransen_lista,
             left=gallande_hast_lista, color="green", label="Överskridning")

    plt.xlabel("Hastighet")
    plt.legend()
    plt.tight_layout()
    plt.show()

def hastighetkommun(fordon_over_grans, plats_data):
    """Kombinerar överträdelselistan med platsfilen för att visa
    kommun och vägnummer för varje registrerad överträdelse."""

    # Bygg ett uppslagsverk: MätplatsID -> [Namn, Vägnummer, Kommun]
    # Så vi snabbt kan slå upp platsinfo för varje mätplats-ID
    plats_per_id = {}
    for plats_rad in plats_data[1:]:
        matplats_id = plats_rad[0]
        plats_per_id[matplats_id] = plats_rad[1:]   # [Namn, Vägnummer, Kommun]

    antal_overtradelser = len(fordon_over_grans)
    print(f"Hastighetsöverträdelserna skedde vid följande {antal_overtradelser} platser.")
    print(f"{'Tid':<10} {'MätplatsID':<12} {'Kommun':<16} {'Vägnummer':<12} {'Hastighet':>9}")
    print("-" * 65)

    for kamera_rad in fordon_over_grans:
        matplats_id      = kamera_rad[0]
        klockslag        = kamera_rad[4]
        uppmatt_hastighet = kamera_rad[2]

        if matplats_id in plats_per_id:
            platsinfo  = plats_per_id[matplats_id]
            vagnummer  = platsinfo[1]
            kommunnamn = platsinfo[2]
        else:
            # Mätplatsen saknas i platsfilen – visa tydliga platshållare
            vagnummer  = "okänt"
            kommunnamn = "okänd"

        print(f"{klockslag:<10} {matplats_id:<12} {kommunnamn:<16} {vagnummer:<12} {uppmatt_hastighet:>9}")

# Deluppgift 6: Funktioner från deluppgift 5 i ordning.
# Skriv din kod här:

# –Antal fordon per timme (kl. 07–17)
def bilar_timme(kamera_data):
    """Räknar totalt antal registrerade fordon per heltimma (07–17)
    och visar resultatet som ett linjediagram."""

    # Skapa en räknare med startvärdet 0 för varje timma 07–17
    fordon_per_timme = {timme: 0 for timme in range(7, 18)}

    for kamera_rad in kamera_data[1:]:
        # Använd datetime för att plocka ut timmen ur tidssträngen "HH:MM:SS"
        tidstext = kamera_rad[4]
        tid_som_objekt = datetime.strptime(tidstext, "%H:%M:%S")
        aktuell_timme  = tid_som_objekt.hour

        # Räkna bara timmar som ligger inom spannet 07–17
        if aktuell_timme in fordon_per_timme:
            fordon_per_timme[aktuell_timme] += 1

    # Bygg x-axeln som datetime-objekt (krävs för mdates-formateraren)
    x_tidpunkter = [datetime.strptime(f"{t:02d}:00", "%H:%M") for t in sorted(fordon_per_timme)]
    y_antal_fordon = [fordon_per_timme[t] for t in sorted(fordon_per_timme)]

    # Rita linjediagrammet
    plt.figure(figsize=(10, 6))
    plt.plot(x_tidpunkter, y_antal_fordon)
    plt.title("Antal fordon per timma mellan kl. 07:00 och 17:00")
    plt.xlabel("Tid")
    plt.ylabel("Antal registrerade fordon")

    # Formatera x-axeln så att varje timma visas som HH:MM
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    plt.gca().xaxis.set_major_locator(mdates.HourLocator())
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# Huvudprogram med Meny från deluppgift 1. Använd menyrubriker enl. uppgiftsbeskrivningen.
# Skriv din kod här:

# –Huvudmeny
def visa_meny():
    """Skriver ut programmets huvudmeny."""
    print("\n1. Hämta data från fil (obs måste göras först 1 gång). [Upg2]")
    print("2. Analysera data")
    print("   a. Antal bilar.     [Upg3]")
    print("   b. Antal kameror.   [Upg4]")
    print("   c. För fort.        [Upg5]")
    print("   d. Bilar per timme. [Upg6]")
    print("3. Avsluta")

def main():
    """Programmets startpunkt. Visar menyn i en loop tills användaren
    väljer alternativ 3 (Avsluta)."""

    # Håller de inlästa filerna tillgängliga så länge programmet körs.
    # Startar som None så vi kan kontrollera om inläsningen gjorts ännu.
    inlast_kameradata = None
    inlast_platsdata  = None

    while True:
        visa_meny()
        menyval = input("\nVälj menyalternativ (1-3): ").strip()

        #  Val 1: Läs in de två datafilerna 
        if menyval == "1":
            print("\nAnge sökväg och filnamn för de två CSV-filerna.")
            print("Trycker du bara Enter används standardnamnen i arbetsmappen.\n")

            kamerafil_sokv = input("Sökväg & namn för kameraData.csv  (Enter = kameraData.csv): ") or "kameraData.csv"
            platsfil_sokv  = input("Sökväg & namn för platsData.csv   (Enter = platsData.csv):  ") or "platsData.csv"

            inlast_kameradata = read_file(kamerafil_sokv)
            inlast_platsdata  = read_file(platsfil_sokv)

            # Visa de tre första raderna som bekräftelse på att inläsningen lyckades
            print("\nKameradata-filen (de 3 första raderna):")
            print(" ", inlast_kameradata[:3])
            print("\nPlatsdata-filen (de 3 första raderna):")
            print(" ", inlast_platsdata[:3])

        #  Val 2: Analysera inläst data 
        elif menyval == "2":
            # Kontrollera att val 1 körts minst en gång innan analys tillåts
            if inlast_kameradata is None or inlast_platsdata is None:
                print("\nDu måste först välja alternativ 1 och läsa in datafilerna!")
                continue

            print("\n  a. Antal bilar.")
            print("  b. Antal kameror.")
            print("  c. För fort.")
            print("  d. Bilar per timme.")
            undermenyval = input("\nVälj undermenyalternativ (a-d): ").strip().lower()

            if undermenyval == "a":
                antal_bilar(inlast_kameradata)

            elif undermenyval == "b":
                antal_kameror(inlast_platsdata)

            elif undermenyval == "c":
                # Kör alla tre delfunktioner för uppgift 5 i rätt ordning
                fordon_over_grans, grans_procent = hastighetplus(inlast_kameradata)
                hastighetplusdiagram(fordon_over_grans, grans_procent)
                hastighetkommun(fordon_over_grans, inlast_platsdata)

            elif undermenyval == "d":
                bilar_timme(inlast_kameradata)

            else:
                print("Ogiltigt underval – ange a, b, c eller d.")

        #  Val 3: Avsluta programmet 
        elif menyval == "3":
            print("\nProgrammet avslutas.")
            break

        #  Allt annat är ett ogiltigt menyval 
        else:
            print("Ogiltigt menyval – ange 1, 2 eller 3.")

# Programmet startar här
main()

