"""The rules page of Code Breaker in every language (machine translated but English and Danish)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

R = {
 "en-US": (["show the rules", "what are the rules", "the rules", "rules"], "Rules", [
   "Emkay hides a code of 4 colours from 6 (easy: 3 from 4, hard: 5 from 8). A colour can come more than once.",
   "Guess it by saying the colours in order, for example: red, blue, green, yellow.",
   "A gold pin: a right colour in the right place.",
   "A white ring: a right colour, but in the wrong place.",
   "Crack the code in 10 guesses (hard: 12).",
   "Or let Emkay guess: think of a code, and answer each guess with two numbers - right place, and right colour in the wrong place."]),
 "da-DK": (["vis reglerne", "hvad er reglerne", "reglerne", "regler"], "Regler", [
   "Emkay gemmer en kode på 4 farver af 6 (let: 3 af 4, svær: 5 af 8). En farve kan komme flere gange.",
   "Gæt den ved at sige farverne i rækkefølge, fx: rød, blå, grøn, gul.",
   "En guldprik: en rigtig farve på rigtig plads.",
   "En hvid ring: en rigtig farve, men på forkert plads.",
   "Knæk koden på 10 gæt (svær: 12).",
   "Eller lad Emkay gætte: find på en kode, og svar på hvert gæt med to tal - rigtig plads, og rigtig farve på forkert plads."]),
 "de-DE": (["zeig die regeln", "was sind die regeln", "die regeln", "regeln"], "Regeln", [
   "Emkay versteckt einen Code aus 4 von 6 Farben (leicht: 3 von 4, schwer: 5 von 8). Eine Farbe kann mehrmals vorkommen.",
   "Rate ihn, indem du die Farben der Reihe nach sagst, zum Beispiel: rot, blau, grün, gelb.",
   "Ein goldener Stift: eine richtige Farbe am richtigen Platz.",
   "Ein weißer Ring: eine richtige Farbe, aber am falschen Platz.",
   "Knacke den Code in 10 Versuchen (schwer: 12).",
   "Oder lass Emkay raten: denk dir einen Code aus und antworte auf jeden Versuch mit zwei Zahlen - richtiger Platz, und richtige Farbe am falschen Platz."]),
 "nl-NL": (["laat de regels zien", "wat zijn de regels", "de regels", "regels"], "Regels", [
   "Emkay verstopt een code van 4 kleuren uit 6 (makkelijk: 3 uit 4, moeilijk: 5 uit 8). Een kleur kan vaker voorkomen.",
   "Raad hem door de kleuren op volgorde te zeggen, bijvoorbeeld: rood, blauw, groen, geel.",
   "Een gouden pin: een goede kleur op de goede plek.",
   "Een witte ring: een goede kleur, maar op de verkeerde plek.",
   "Kraak de code in 10 pogingen (moeilijk: 12).",
   "Of laat Emkay raden: bedenk een code en antwoord op elke poging met twee getallen - goede plek, en goede kleur op de verkeerde plek."]),
 "fr-FR": (["montre les règles", "quelles sont les règles", "les règles", "règles"], "Règles", [
   "Emkay cache un code de 4 couleurs parmi 6 (facile : 3 parmi 4, difficile : 5 parmi 8). Une couleur peut revenir plusieurs fois.",
   "Devine-le en disant les couleurs dans l'ordre, par exemple : rouge, bleu, vert, jaune.",
   "Une fiche dorée : une bonne couleur à la bonne place.",
   "Un anneau blanc : une bonne couleur, mais à la mauvaise place.",
   "Casse le code en 10 essais (difficile : 12).",
   "Ou laisse Emkay deviner : imagine un code et réponds à chaque essai avec deux nombres - bonne place, et bonne couleur à la mauvaise place."]),
 "es-ES": (["enseña las reglas", "cuáles son las reglas", "las reglas", "reglas"], "Reglas", [
   "Emkay esconde un código de 4 colores entre 6 (fácil: 3 entre 4, difícil: 5 entre 8). Un color puede repetirse.",
   "Adivínalo diciendo los colores en orden, por ejemplo: rojo, azul, verde, amarillo.",
   "Una clavija dorada: un color correcto en su sitio.",
   "Un anillo blanco: un color correcto, pero en el sitio equivocado.",
   "Descifra el código en 10 intentos (difícil: 12).",
   "O deja que Emkay adivine: piensa un código y responde a cada intento con dos números - en su sitio, y color correcto en el sitio equivocado."]),
 "it-IT": (["mostra le regole", "quali sono le regole", "le regole", "regole"], "Regole", [
   "Emkay nasconde un codice di 4 colori tra 6 (facile: 3 tra 4, difficile: 5 tra 8). Un colore può ripetersi.",
   "Indovinalo dicendo i colori in ordine, per esempio: rosso, blu, verde, giallo.",
   "Un piolo d'oro: un colore giusto al posto giusto.",
   "Un anello bianco: un colore giusto, ma al posto sbagliato.",
   "Scassa il codice in 10 tentativi (difficile: 12).",
   "Oppure lascia indovinare Emkay: pensa a un codice e rispondi a ogni tentativo con due numeri - posto giusto, e colore giusto al posto sbagliato."]),
 "ca-ES": (["mostra les regles", "quines són les regles", "les regles", "regles"], "Regles", [
   "L'Emkay amaga un codi de 4 colors entre 6 (fàcil: 3 entre 4, difícil: 5 entre 8). Un color es pot repetir.",
   "Endevina'l dient els colors en ordre, per exemple: vermell, blau, verd, groc.",
   "Una clavilla daurada: un color correcte al seu lloc.",
   "Un anell blanc: un color correcte, però al lloc equivocat.",
   "Trenca el codi en 10 intents (difícil: 12).",
   "O deixa que l'Emkay endevini: pensa un codi i respon cada intent amb dos nombres - al seu lloc, i color correcte al lloc equivocat."]),
 "pt-BR": (["mostre as regras", "quais são as regras", "as regras", "regras"], "Regras", [
   "A Emkay esconde um código de 4 cores entre 6 (fácil: 3 entre 4, difícil: 5 entre 8). Uma cor pode se repetir.",
   "Adivinhe dizendo as cores em ordem, por exemplo: vermelho, azul, verde, amarelo.",
   "Um pino dourado: uma cor certa no lugar certo.",
   "Um anel branco: uma cor certa, mas no lugar errado.",
   "Quebre o código em 10 tentativas (difícil: 12).",
   "Ou deixe a Emkay adivinhar: pense num código e responda cada tentativa com dois números - lugar certo, e cor certa no lugar errado."]),
 "pt-PT": (["mostra as regras", "quais são as regras", "as regras", "regras"], "Regras", [
   "A Emkay esconde um código de 4 cores entre 6 (fácil: 3 entre 4, difícil: 5 entre 8). Uma cor pode repetir-se.",
   "Adivinha dizendo as cores por ordem, por exemplo: vermelho, azul, verde, amarelo.",
   "Um pino dourado: uma cor certa no sítio certo.",
   "Um anel branco: uma cor certa, mas no sítio errado.",
   "Quebra o código em 10 tentativas (difícil: 12).",
   "Ou deixa a Emkay adivinhar: pensa num código e responde a cada tentativa com dois números - sítio certo, e cor certa no sítio errado."]),
 "gl-ES": (["amosa as regras", "cales son as regras", "as regras", "regras"], "Regras", [
   "Emkay agocha un código de 4 cores entre 6 (fácil: 3 entre 4, difícil: 5 entre 8). Unha cor pode repetirse.",
   "Adivíñao dicindo as cores en orde, por exemplo: vermello, azul, verde, amarelo.",
   "Un pino dourado: unha cor correcta no seu sitio.",
   "Un anel branco: unha cor correcta, pero no sitio equivocado.",
   "Rompe o código en 10 intentos (difícil: 12).",
   "Ou deixa que Emkay adiviñe: pensa un código e responde cada intento con dous números - no seu sitio, e cor correcta no sitio equivocado."]),
 "eu-ES": (["erakutsi arauak", "zeintzuk dira arauak", "arauak"], "Arauak", [
   "Emkayk 6 koloretatik 4ko kode bat ezkutatzen du (erraza: 4tik 3, zaila: 8tik 5). Kolore bat errepika daiteke.",
   "Asmatu koloreak ordenan esanez, adibidez: gorria, urdina, berdea, horia.",
   "Urrezko ziria: kolore zuzena toki egokian.",
   "Eraztun zuria: kolore zuzena, baina toki okerrean.",
   "Hautsi kodea 10 saiakeratan (zaila: 12).",
   "Edo utzi Emkayri asmatzen: pentsa kode bat, eta erantzun saiakera bakoitzari bi zenbakirekin - toki egokian, eta kolore zuzena toki okerrean."]),
 "sv-SE": (["visa reglerna", "vad är reglerna", "reglerna", "regler"], "Regler", [
   "Emkay gömmer en kod med 4 färger av 6 (lätt: 3 av 4, svår: 5 av 8). En färg kan komma flera gånger.",
   "Gissa den genom att säga färgerna i ordning, till exempel: röd, blå, grön, gul.",
   "En guldpinne: en rätt färg på rätt plats.",
   "En vit ring: en rätt färg, men på fel plats.",
   "Knäck koden på 10 gissningar (svår: 12).",
   "Eller låt Emkay gissa: hitta på en kod och svara på varje gissning med två tal - rätt plats, och rätt färg på fel plats."]),
 "nb-NO": (["vis reglene", "hva er reglene", "reglene", "regler"], "Regler", [
   "Emkay gjemmer en kode med 4 farger av 6 (lett: 3 av 4, vanskelig: 5 av 8). En farge kan komme flere ganger.",
   "Gjett den ved å si fargene i rekkefølge, for eksempel: rød, blå, grønn, gul.",
   "En gullpinne: en riktig farge på riktig plass.",
   "En hvit ring: en riktig farge, men på feil plass.",
   "Knekk koden på 10 gjetninger (vanskelig: 12).",
   "Eller la Emkay gjette: finn på en kode, og svar på hver gjetning med to tall - riktig plass, og riktig farge på feil plass."]),
}

if __name__ == "__main__":
    for lang, (q, heading, page) in R.items():
        f = ROOT / "locale" / lang / "codebreaker.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        d["help"] = [h for h in d["help"] if h not in q]
        d["rules_q"], d["rules_heading"], d["rules_page"] = q, heading, page
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("rules", lang)
