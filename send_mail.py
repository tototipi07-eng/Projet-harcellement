

import json
import os
import random
import smtplib
import sys
from email.message import EmailMessage
from email.utils import formataddr, formatdate, make_msgid
from html import escape
from pathlib import Path
import requests


COUNTER_FILE = Path(__file__).parent / "counter.json"

SITE_URL = "https://tototipi07-eng.github.io/Projet-harcellement/"
FALLBACK_URL = "https://raw.githubusercontent.com/tototipi07-eng/Projet-harcellement/main/secours.jpg"

SENDER_NAME = "Projet Harcèlement"
SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 465
TIMEOUT = 15  
MAX_IMAGE_BYTES = 8 * 1024 * 1024

CAPTIONS = [
    
    "Cet animal te dit bonne journée. Moi aussi, mais lui est plus mignon.",
    "Je crois que tu oublies parfois à quel point tu peux être géniale.",
    "Message rapide pour te souhaiter une bonne journée.",
    "Il fallait bien que quelqu'un te rappelle que tu es incroyable.",
    "J'aime beaucoup la personne que tu es.",
    #"Il y a des gens qu'on apprécie. Et puis il y a toi.",
    "Le monde est plus sympa avec des personnes comme toi dedans.",
    "Cet animal a étudié ton dossier. Verdict : beaucoup trop attachante.",
    "Ce message ne sert à rien, à part te rappeler que quelqu'un pense à toi.",
    "a force de te voir, j'ai l'impression que le monde est plus beau.",
    "Je t'aime bien. Genre beaucoup. Genre vraiment beaucoup. Genre ça devient gênant.",
    "tu connais la valuer d'un moment que lorsque que ça devient un souvenir",
    #"peut-être que quand ce texte sera lu, je serai au mexique, mais je voulais te dire que tu me manques dans tout les cas",
    "tu penses à quoi en ce moment ? ",
    

    "Peu importe quand ou où je suis, quand tu m'écris, je souris.", 
    "Quand on se prend dans les bras, j’adore cette seconde où je te sens décider que ça va durer encore un peu.",

    "Avant toi, j’avais l’impression d’avoir tout. Avec toi, j’ai l’impression de n’avoir plus besoin de rien.",
    "Bonjour toi. Juste un petit mail pour te dire que tu es ma pensée préférée.",
    
    "J'espère que ta journée sera aussi douce que ton sourire de golden .",
    "Tu rends mes journées ordinaires beaucoup moins ordinaires.",
    "Je t'envoie un câlin. Il n'a pas de date d'expiration.",
    "Rappel du jour : tu es belle, tu es drôle, et j'ai de la chance.",
    "Tu sais ce qui t'irait très bien aujourd'hui ? Mes bras autour de toi.",
    "J'espère que tu souris en lisant ça. Sinon, recommence.",
    "même si tu as dit que je resemble à regelegorila, je t'aime quand même",
    "Je ne sais pas ce que tu fais là, maintenant, mais tu me manques un peu.",
    #"j'aurais kiffer qu'on aille au zoo, le problème c'est que j'ai peur qu'ils te gardent",
    #"je crois que l'animal dit que tu dois être heureuse aujourd'hui. je traduis comme je peux :)",
    #"J'espère que ta journée se passe aussi bien que tu le mérites.",
    #"Il y a des personnes qu'on croise, et puis il y a celles qu'on est content d'avoir rencontrées.",
    #"J'espère que quelque chose de bien t'arrivera aujourd'hui.",
    #"Je pense que les couchers de soleil sont un peu jaloux de toi car t'es belle de ouff genre un trucccc .",
    #"Sans toi le monde est moche",
    #"Prends soin de toi, j'ai pas de modèle de rechange.",

    #"Tu prends beaucoup de place dans ma tête pour quelqu'un qui paie pas de loyer.",
    #"tu es mon soleil, a chaque fois que je te vois , j'ai mal aux yeux",
    #"chaque personne que vous rencontrez est en train de mener un combat dont vous ne savez rien. Soyez toujours gentil. Robin Williams",


    #"Historique google d'un chat: -Comment attraper le point rouge ?",
    #"Historique google d'un chat: -HumainGPT",
    #"Historique google d'un chat: -Top 7 des meilleurs endroits pour chier dans la maison Top 7 Faaavééé",
    #"Historique google d'un chat: -L'eau des toilettres est-elle potable ?",
    #"Historique Google d'un chat : Top 10 des objets à faire tomber d'une étagère quand personne ne regarde",
    #"Historique Google d'un chat : Différence entre câlin et tentative d'assassinat par étouffement",
    #"wow tu dois venir du ciel parce que la juste t'as pas raté",
    #"J'ai appelé le 17 pour signaler un vol. Tu m'as volé mon cœur.",
    "Je crois qu'on devrait apprendre à se connaître. Pour la science.",
    #"pense à boire de l'eau ",
    #"Alerte météo : risque élevé de penser à toi aujourd'hui.",

    #"proverbe: Tout paraît impossible jusqu'à ce que quelqu'un le fasse. Puis ça devient un tuto YouTube.",
    #"Chaque jour, quelqu'un regarde une porte sur laquelle il est écrit 'tirer' et il pousse comme un con.",
    #"Historique Google d'un escargot : Comment aller plus vite",
    #"Historique Google d'un panda : Est-ce qu'on peut dormir plus de 24 heures par jour ?",
    #"Pensée inutile du jour : une lasagne est-elle un gâteau de pâtes ?",
    #"Pensée inutile du jour : si les tomates sont des fruits, le ketchup est-il un jus de fruit ?",
    #"Pensée inutile du jour : pourquoi les pizzas sont vendues dans des boîtes carrées ?",
    #"Historique Google d'une girafe : Mal de gorge permanence normal ?",
    #"Historique Google d'un castor : Barrage tuto débutant",
]   

def photo_chat():
    r = requests.get("https://api.thecatapi.com/v1/images/search", timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()[0]["url"]


def photo_chien():
    r = requests.get("https://dog.ceo/api/breeds/image/random", timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()["message"]

def photo_renard():
    r = requests.get("https://randomfox.ca/floof/", timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()["image"]

def photo_capybara():
    r = requests.get("https://api.capy.lol/v1/capybara?json=true", timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()["data"]["url"]


SOURCES = [
    ("chat", photo_chat),
    ("chien", photo_chien),
    ("capybara", photo_capybara),
]


def telecharger(url):
    r = requests.get(url, timeout=TIMEOUT)
    r.raise_for_status()
    content_type = r.headers.get("Content-Type", "").split(";")[0].strip().lower()
    if not content_type.startswith("image/"):
        raise ValueError(f"Contenu inattendu : {content_type or 'inconnu'}")
    if len(r.content) > MAX_IMAGE_BYTES:
        raise ValueError("Image trop lourde")
    maintype, subtype = content_type.split("/", 1)
    return r.content, maintype, subtype


def recuperer_photo():
    sources = SOURCES[:]
    random.shuffle(sources)
    for animal, fetch in sources:
        try:
            return animal, telecharger(fetch())
        except Exception as err:  # noqa: BLE001 - on veut tout rattraper ici
            print(f"[photo] {animal} indisponible : {err}")

    try:
        print("[photo] utilisation de la photo de secours")
        return "animal mystère", telecharger(FALLBACK_URL)
    except Exception as err:  # noqa: BLE001
        print(f"[photo] photo de secours indisponible : {err}")
        return None, None


def lire_compteur():
    with open(COUNTER_FILE, encoding="utf-8") as f:
        return int(json.load(f)["count"])


def ecrire_compteur(valeur):
    with open(COUNTER_FILE, "w", encoding="utf-8") as f:
        json.dump({"count": valeur}, f)
        f.write("\n")

def construire_mail(expediteur, destinataire, numero, animal, image):
    legende = random.choice(CAPTIONS)
    sujet = f"Harcèlement : ton {animal} du jour"
    if image is None:
        sujet = f"Harcèlement: les animaux sont en grève"
        legende = "Les animaux sont en grève aujourd'hui, mais le harcèlement continue."

    msg = EmailMessage()
    msg["Subject"] = sujet
    msg["From"] = formataddr((SENDER_NAME, expediteur), charset="utf-8")
    msg["To"] = destinataire
    msg["Date"] = formatdate(localtime=True)

    texte = (
        f"{legende}\n\n"
        f"Harcèlement \n"
        f"clique ici pour le site officiel : {SITE_URL}\n"
    )
    msg.set_content(texte)

    cid = make_msgid(domain="harcelement.local")
    bloc_photo = ""
    if image is not None:
        bloc_photo = (
            f'<img src="cid:{cid[1:-1]}" alt="Photo du jour" '
            'style="max-width:100%;border-radius:12px;margin:16px 0;">'
        )

    html = f"""\
<html>
  <body style="font-family:Arial,Helvetica,sans-serif;background:#faf7f2;margin:0;padding:24px;">
    <div style="max-width:480px;margin:0 auto;text-align:center;color:#333;">
      <h2 style="margin-bottom:4px;">Harcèlement du jour</h2>
      {bloc_photo}
      <p style="font-size:16px;line-height:1.5;">{escape(legende)}</p>
      <p style="font-size:13px;color:#888;">
        <a href="{escape(SITE_URL)}" style="color:#888;">Consulter le compteur officiel</a>
      </p>
    </div>
  </body>
</html>
"""
    msg.add_alternative(html, subtype="html")

    if image is not None:
        octets, maintype, subtype = image
        msg.get_payload()[1].add_related(octets, maintype, subtype, cid=cid)

    return msg


def envoyer(msg, utilisateur, mot_de_passe):
    with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, timeout=30) as smtp:
        smtp.login(utilisateur, mot_de_passe)
        smtp.send_message(msg)


def main():
    utilisateur = os.environ.get("SMTP_USER", "").strip()
    mot_de_passe = os.environ.get("SMTP_PASSWORD", "").replace(" ", "")
    destinataire = os.environ.get("DEST_EMAIL", "").strip()

    manquantes = [
        nom
        for nom, valeur in [
            ("SMTP_USER", utilisateur),
            ("SMTP_PASSWORD", mot_de_passe),
            ("DEST_EMAIL", destinataire),
        ]
        if not valeur
    ]
    if manquantes:
        sys.exit(f"Variables d'environnement manquantes : {', '.join(manquantes)}")

    numero = lire_compteur() + 1
    animal, image = recuperer_photo()

    msg = construire_mail(utilisateur, destinataire, numero, animal, image)
    envoyer(msg, utilisateur, mot_de_passe)
    
    ecrire_compteur(numero)
    print(f"[ok] mail n°{numero} envoyé ({'avec' if image else 'sans'} photo)")


if __name__ == "__main__":
    main()