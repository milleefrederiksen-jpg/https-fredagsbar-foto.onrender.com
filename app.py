from flask import Flask
import random

app = Flask(__name__)

# 1️⃣ HER skriver du ALLE jeres opgaver
opgaver = [


    "Tag et billede, hvor du spiller James Bond (meget cool, meget seriøs)",
    "Tag et billede, hvor du tager solbriller på indendørs og spiller VIP",
    "Tag et billede, hvor du tager en bong (kan være symbolsk eller fake)",
    "Tag et billede, hvor du er hovedpersonen i en film",
    "Tag et billede, hvor du spiller skurken i en dårlig actionfilm",
    "Tag et billede, hvor du lader som om, du er DJ",
    "Tag et billede, hvor du spiller bodyguard for en anden",
    "Tag et billede, hvor du er med i et realityprogram",
    "Tag et billede, hvor du jubler helt uden grund",
    "Tag et billede, hvor du fryser midt i en bevægelse",
    "Tag et billede, hvor du laver ekstrem øjenkontakt med kameraet",
    "Tag et billede, hvor du prøver at se meget cool ud og fejler",
    "Tag et billede, hvor du laver verdens dårligste pose med vilje",
    "Tag et billede, hvor du er main character energy",
    "Tag et billede, hvor du lader som om, du holder en vigtig tale",
    "Tag et billede, hvor du spiller bartender i en film",
    "Tag et billede, hvor du laver en meget dramatisk entré",
    "Tag et billede, hvor du spiller paparazzi",
    "Tag et billede, hvor du er VIP til festen",
    "Tag et billede, hvor du ser alt for seriøs ud til situationen",
    "Tag et billede, hvor du laver en falsk high-five",
    "Tag et billede, hvor du og en anden laver samme håndtegn",
    "Tag et billede, hvor du er statist i en meget dramatisk scene",
    "Tag et billede, hvor du ser ekstremt tilfreds ud uden grund",
    "Tag et billede, hvor du tager solbriller på indendørs",
    "Tag et billede, hvor du tager en bong (kan være symbolsk eller fake)",
    "Tag et billede, hvor du skåler med den første person, du ser",
    "Tag et billede, hvor du laver den værst tænkelige pose med vilje",
    "Tag et billede, hvor du lader som om, du er DJ",
    "Tag et billede, hvor alle peger på den samme person",
    "Tag et billede, hvor du fryser midt i en bevægelse",
    "Tag et billede, hvor du laver ekstrem øjenkontakt med kameraet",
    "Tag et billede, hvor du ser alt for seriøs ud til situationen",
    "Tag et billede, hvor du jubler helt uden grund",
    "Tag et billede, hvor du står alt for tæt på nogen",
    "Tag et billede, hvor du lader som om, du holder en vigtig tale",
    "Tag et billede, hvor du prøver at se meget cool ud og fejler",
    "Tag et billede, hvor du laver en meget dramatisk entré",
    "Tag et billede, hvor du lader som om, du er hovedpersonen",
    "Tag et billede, hvor alle kigger i samme retning",
    "Tag et billede, hvor du laver verdens dårligste dansebevægelse",
    "Tag et billede, hvor du lader som om, noget meget vigtigt sker",
    "Tag et billede, hvor du laver en overdreven reaktion på ingenting",
    "Tag et billede, hvor du ser ud som om, du har misforstået festen",
    "Tag et billede, hvor du og en anden laver samme håndtegn",
    "Tag et billede, hvor du lader som om, du er blevet paparazzi-fotograferet",
    "Tag et billede, hvor du laver en falsk high-five",
    "Tag et billede, hvor du prøver at være mystisk",
    "Tag et billede, hvor du ser ekstremt tilfreds ud uden grund"
    "Tag et billede, hvor du lader som om, noget meget vigtigt sker"
     "Tag et billede, hvor I skåler meget voldsomt",
    "Tag et billede, hvor én er DJ uden udstyr",
    "Tag et billede, hvor alle laver samme håndtegn",
    "Tag et billede, hvor I jubler helt uden grund",
    "Tag et billede, hvor én holder en imaginær tale",
    "Tag et billede, hvor I står alt for tæt",
    "Tag et billede, hvor én laver en alt for sej entré",
    "Tag et billede, hvor I alle fryser som statuer",
    "Tag et billede, hvor én prøver at være cool og ikke er det",
    "Tag et billede, hvor I laver 'albumcover'-stemning"
]
   
@app.route("/")
def random_opgave():
    # 2️⃣ Python vælger EN tilfældig opgave
    valgt_opgave = random.choice(opgaver)

    # 3️⃣ Python viser opgaven på en webside
    return f"""
    <h1>📸 Foto-opgave</h1>
    <h2>{valgt_opgave}</h2>
    <p>Opdatér siden eller scan igen for ny opgave</p>
    """

if __name__ == "__main__":
    app.run()
