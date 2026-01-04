import smtplib
from email.mime.text import MIMEText
import random

# ====== CONFIGURATIE ======
jouw_email = "madsbos2004@gmail.com"
jouw_app_wachtwoord = "czvasdnmqfjmqpky"

# ====== GEVORMDE VRAAGPAREN ======
vraagparen = [
    {
        "hoofd": "Hoeveel geld zou je maximaal uitgeven aan schoenen? Schrijf alleen het getal op, niet het euroteken.",
        "imposter": "Schrijf een getal tussen 0 en 1000 op."
    },
    {
        "hoofd": "Hoeveel uur per dag zit je op je telefoon? Schrijf alleen het getal op.",
        "imposter": "Schrijf een getal tussen 0 en 12 op."
    },
    {
        "hoofd": "Hoeveel kinderen zou je willen?",
        "imposter": "Schrijf een getal tussen 0 en 5 op."
    },
    {
        "hoofd": "Hoeveel uur per week sport je gemiddeld? Schrijf alleen het getal op.",
        "imposter": "Schrijf een getal tussen 0 en 40 op."
    },
    {
        "hoofd": "Hoe oud zou je maximaal een partner accepteren?",
        "imposter": "Schrijf een leeftijd tussen 18 en 70 op."
    },
    {
        "hoofd": "Welk cijfer zou je jezelf geven voor knapheid?",
        "imposter": "Schrijf een getal tussen 0 en 10 op."
    },
    {
        "hoofd": "Hoeveel dagen van het jaar heb je alcohol gedronken?",
        "imposter": "Schrijf een getal tussen 0 en 365 op."
    },
    {    
        "hoofd": "Hoeveel dates heb je gehad in je leven?",
        "imposter": "Schrijf een getal tussen 0 en 10 op."
    },
    { 
        "hoofd": "Rate hoe grappig de persoon rechts van je is op een schaal van 1 tot 10. Probeer niet te vragen wie rechts van je zit.",
        "imposter": "Schrijf een getal tussen 1 en 10 op."
    },
    {
        "hoofd": "Op welke leeftijd had je je eerste kus? Als je nog geen kus hebt gehad, schrijf dan je moemntele leeftijd op.",
        "imposter": "Schrijf een getal tussen 7 en je momentele leeftijd op."
    },
    {
        "hoofd": "Welk jaar was je lievelingsjaar to nu toe vanaf 2008? Schrijf alleen het jaar op.",
        "imposter": "Schrijf een jaartal tussen 2008 en het huidige jaar op"
    },
    {
        "hoofd": "",
        "imposter": ""
    },
    {
        "hoofd": "Hoeveel vrienden heb je? Schrijf alleen het getal op.",
        "imposter": "Schrijf een getal tussen 0 en 100 op."
    },
    {
        "hoofd": "Waar zou jij je eerste date hebben?",
        "imposter": "Schrijf een overrated date locatie op."
    },
    {
        "hoofd": "Welke hondenras zou jij het liefst hebben?",
        "imposter": "Wat is het grootste hondenras dat je kent?"
    },
    {
        "hoofd": "Hoeveel talen spreek je (een beetje)? Schrijf alleen het getal op.",
        "imposter": "Schrijf een getal tussen 1 en 5 op."
    },
    {
        "hoofd": "Wat is het meest underrated eten?",
        "imposter": "Welk eten vind jij echt vies?"
    },
    {
        "hoofd": "Wat is de grootste red flag bij een meid?",
        "imposter": "Wat is een vervelende eigenschap van een meid waar je meestal wel mee kan leven?"
    },
    {
        "hoofd": "Als jij een pedofiel was, waar zou je dan hunten?",
        "imposter": "Waar zou jij graag nog een date willen hebben in je leven?"
    },
    {
        "hoofd": "Welke cup maat vind jij het leukst bij een meid? Schrijf alleen de letter op.",
        "imposter": "Schrijf een letter tussen A en H op."
    },
    {
        "hoofd": "Voor hoeveel euro zou jij degene links van je redden van Herpes?", 
        "imposter": "Schrijf een getal tussen 0 en 10000 op."
    },
    {
        "hoofd": "Een simpele vraag: Zou je een kat aaien, opeten voor proteïne of verkopen voor geld?",
        "imposter": "Schrijf 1 van de 3 dingen op: aaien, opeten of verkopen."
    },
    { 
        "hoofd": "Schrijf een lied op wat een lelijke meid zou luisteren.",
        "imposter": "Wat is je lievelingslied?"
    }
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

def run_round(spelers_emails, num_imposters, vraagparen):
    if len(vraagparen) < 1:
        print("⚠️ Geen vragen meer beschikbaar!")
        return

    if vraag_yes_no("Nieuwe ronde? Wil je vragen versturen?") != "yes":
        return

    # Selecteer een vraagpaar
    geselecteerde_vraag = random.choice(vraagparen)
    vraagparen.remove(geselecteerde_vraag)

    hoofdvraag = geselecteerde_vraag["hoofd"]
    impostervraag = geselecteerde_vraag["imposter"]

    # Kies imposters
    imposters = random.sample(spelers_emails, num_imposters)
    normale_spelers = [email for email in spelers_emails if email not in imposters]

    # Verstuur e-mails
    for email in normale_spelers:
        send_email(email, "Jouw vraag voor deze ronde", f"Vraag: {hoofdvraag}")
    for email in imposters:
        send_email(email, "Jouw vraag voor deze ronde", f"Vraag: {impostervraag}")

    klaar = input("Emails zijn verstuurd. Typ 'yes' om de echte (hoofd)vraag te tonen: ").strip().lower()
    while klaar != "yes":
        klaar = input("Typ 'yes' als je klaar bent: ").strip().lower()

    print(f"\n>>> DE ECHTE VRAAG: {hoofdvraag}\n")

    input("Klaar met deze ronde? Typ 'yes' om verder te gaan... ")

# ====== MAIN PROGRAMMA ======

def main():
    print("Free Answer Imposter – Game Setup")

    vooringevulde_spelers = [
        ("Mads", "Mads.bos@hotmail.com"),
        ("Abel", "abelbulthuis@hotmail.com"),
        ("Jurre", "jddejong001@gmail.com"),
        ("Robin", "Schrama03@gmail.com"),
        ("Koen", "koen.baltus@gmail.com"),
        ("Tim", "tjdejong002@gmail.com")
    ]

    spelers_emails = []

    if vooringevulde_spelers:
        gebruik_vooringevuld = vraag_yes_no("Wil je de vooraf ingestelde spelers gebruiken?") == "yes"
        if gebruik_vooringevuld:
            spelers_emails = [email for naam, email in vooringevulde_spelers]

    if not spelers_emails:
        aantal_spelers = vraag_getal("Aantal spelers: ", min=2)
        for i in range(aantal_spelers):
            email = input(f"Voer email in voor speler {i+1}: ").strip()
            spelers_emails.append(email)

    while True:
        max_imposters = len(spelers_emails) - 1
        num_imposters = vraag_getal(f"\nAantal imposters deze ronde (max {max_imposters}): ", min=1, max=max_imposters)
        run_round(spelers_emails, num_imposters, vraagparen)

        if vraag_yes_no("Nog een ronde spelen?") != "yes":
            print("Spel beëindigd.")
            break

# ====== START SCRIPT ======
if __name__ == "__main__":
    main()
