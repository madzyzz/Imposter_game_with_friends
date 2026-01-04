import smtplib
from email.mime.text import MIMEText
import random

# ====== CONFIGURATIE ======
jouw_email = "madsbos2004@gmail.com"
jouw_app_wachtwoord = "czvasdnmqfjmqpky"

# Eén gezamenlijke vragenlijst
alle_vragen = [
    "Wie is het meest waarschijnlijk om een penis te zuigen?",
    "Wie is het meest waarschijnlijk om een threesome te hebben?",
    "Wie is het meest waarschijnlijk om als laatste single te zijn?",
    "Wie is het meest waarschijnlijk om iets racistisch te zeggen?",
    "Wie is het meest waarschijnlijk om introvert te zijn?",
    "Wie is het meest waarschijnlijk om de lekkerste moeder te hebben?",
    "Wie is het meest waarschijnlijk om miljonair te worden?",
    "Wie is het meest waarschijnlijk om met de meeste mensen te hebben geslapen?",
    "Wie is het meest waarschijnlijk om ruzie te zoeken met de politie?",
    "Wie is het meest waarschijnlijk om een monk te worden?",
    "Wie is het meest waarschijnlijk om bang te zijn bij een horrorfilm?",
    "Wie is het meest waarschijnlijk om kaas aan zijn vriendin te geven als cadeau?",
    "Wie is het meest waarschijnlijk om een body pillow te hebben?",
    "Wie is het meest waarschijnlijk om een OnlyFans te beginnen?",
    "Wie is het meest waarschijnlijk om al zijn geld te vergokken?",
    "Wie is het meest waarschijnlijk om vreemd te gaan op zijn (potentiële) vriendin?",
    "Wie is het meest waarschijnlijk om een comedian te worden?",
    "Wie is het meest waarschijnlijk om dictator te worden?",
    "Wie is het meest waarschijnlijk om mee te doen aan Love Island?",
    "Wie is het meest waarschijnlijk om zijn eten op de grond te laten vallen en het toch op te eten?",
    "Wie is het meest waarschijnlijk om een super villain te worden?",
    "Wie is het meest waarschijnlijk om het beste spicy eten te kunnen handelen?",
    "Wie is het meest waarschijnlijk om zijn eigen talkshow te hebben?",
    "Wie is het meest waarschijnlijk om een Nobelprijs te winnen?",
    "Wie is het meest waarschijnlijk om gehackt te worden door een hacker?",
    "Wie is het meest waarschijnlijk om zijn vriendin te laten zitten voor een avond met de boys?",
    "Wie is het meest waarschijnlijk om iets te hebben met een vrouw van 60?",
    "Wie is het meest waarschijnlijk om 'on top' te gaan?",
    "Wie is het knapst?", 
    "Wie is het slimst?",
    "Wie is het meest sportief?",
    "Wie is het meest sociaal?",
    "Wie heeft het beste haar?",
    "Wie heeft de grootste kont?",
    "Wie is het slechts in koken?",
    "Wie is het meest positief ingesteld?",
    "Wie is het meest waarschijnlijk om geen kinderen te nemen?", 
    "Wie is het meest capabel in een gevecht?", 
    "Wie is het meest waarschijnlijk om naakt rond te lopen?",
    "Wie is het meest waarschijnlijk om een onlyfans te starten?",
    "Wie zou de beste youtuber zijn?",
    "Wie zou jij hier het liefst keihard willen neuken?",
    "Wie kan het beste hier koken?", 
    "Wie zou jij hier het liefst daten als het moest?",
    "Wie is hier het meeste dronken geweest op 1 avond?"


]

# ====== HELPERFUNCTIES ======

def vraag_getal(prompt, min=0, max=None):
    while True:
        waarde = input(prompt)
        if not waarde.isdigit():
            print("Ongeldige invoer. Typ een geheel getal.")
            continue
        waarde = int(waarde)
        if waarde < min or (max is not None and waarde > max):
            print(f"Geef een getal tussen {min} en {max}.")
            continue
        return waarde

def vraag_yes_no(prompt):
    while True:
        antwoord = input(prompt + " (yes/no): ").strip().lower()
        if antwoord in ['yes', 'no']:
            return antwoord
        print("Typ 'yes' of 'no'.")

def send_email(ontvanger, onderwerp, inhoud):
    msg = MIMEText(inhoud)
    msg['Subject'] = onderwerp
    msg['From'] = jouw_email
    msg['To'] = ontvanger

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(jouw_email, jouw_app_wachtwoord)
            server.send_message(msg)
        print(f"✅ Email verstuurd naar {ontvanger}")
    except Exception as e:
        print(f"❌ Email mislukt naar {ontvanger}: {e}")

def run_round(spelers_emails, num_imposters, alle_vragen):
    if len(alle_vragen) < 2:
        print("⚠️ Niet genoeg vragen over voor een nieuwe ronde.")
        return

    if vraag_yes_no("Nieuwe ronde? Wil je vragen versturen?") != "yes":
        return

    # Kies twee unieke vragen
    gekozen_vragen = random.sample(alle_vragen, 2)
    hoofdvraag, imposter_vraag = gekozen_vragen[0], gekozen_vragen[1]
    alle_vragen.remove(hoofdvraag)
    alle_vragen.remove(imposter_vraag)

    # Kies imposters
    imposters = random.sample(spelers_emails, num_imposters)
    normale_spelers = [email for email in spelers_emails if email not in imposters]

    # Verstuur e-mails
    for email in normale_spelers:
        send_email(email, "Jouw vraag voor deze ronde", f"Vraag: {hoofdvraag}")
    for email in imposters:
        send_email(email, "Jouw vraag voor deze ronde", f"Vraag: {imposter_vraag}")

    klaar = input("Emails zijn verstuurd. Typ 'yes' om de echte (hoofd)vraag te tonen: ").strip().lower()
    while klaar != "yes":
        klaar = input("Typ 'yes' als je klaar bent: ").strip().lower()

    print(f"\n>>> DE ECHTE VRAAG: {hoofdvraag}\n")

    input("Klaar met deze ronde? Typ 'yes' om verder te gaan... ")

# ====== MAIN PROGRAMMA ======

def main():
    print("Who is Most Likely To – Imposter Game Setup")

    # Hardcoded namen + e-mails
    vooringevulde_spelers = [
        ("Mads", "Mads.bos@hotmail.com"),
        ("Abel", "abelbulthuis@hotmail.com"),
        ("Jurre", "jddejong001@gmail.com"),
        ("Robin", "Schrama03@gmail.com"),
        ("Koen", "koen.baltus@gmail.com"),
        ("Tim", "tjdejong002@gmail.com")
    ]

    spelers_emails = []

    # Keuze: hardcoded of handmatig
    gebruik_vooringevuld = vraag_yes_no("Wil je de vooraf ingestelde spelers gebruiken?") == "yes"
    
    if gebruik_vooringevuld:
        spelers_emails = [email for naam, email in vooringevulde_spelers]
    else:
        aantal_spelers = vraag_getal("Aantal spelers: ", min=2)
        for i in range(aantal_spelers):
            email = input(f"Voer email in voor speler {i+1}: ").strip()
            spelers_emails.append(email)

    # Ronde-loop
    while True:
        max_imposters = len(spelers_emails) - 1
        num_imposters = vraag_getal(f"\nAantal imposters deze ronde (max {max_imposters}): ", min=1, max=max_imposters)
        run_round(spelers_emails, num_imposters, alle_vragen)

        if vraag_yes_no("Nog een ronde spelen?") != "yes":
            print("Spel beëindigd.")
            break

# ====== START SCRIPT ======
if __name__ == "__main__":
    main()
