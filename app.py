from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Catalogue initial avec gestion des images multiples et prix numériques pour le tri
TAPIS = [
    {
        "id": 1,
        "nom": "Ispahan Royal",
        "origine": "Ispahan, Iran",
        "matiere": "Laine et soie naturelle",
        "dimensions": "200 × 300 cm",
        "noeuds": "800 000 nœuds / m²",
        "prix": "1 450 €",
        "prix_nombre": 1450,
        "images": [
            "https://images.unsplash.com/photo-1584285405429-136bf988919c?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1600121848594-d8644e57abab?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1513694203232-719a280e022f?auto=format&fit=crop&w=800&q=80"
        ],
        "description": "Pièce d'exception nouée à la main dans les ateliers d'Ispahan. Motifs floraux traditionnels teints avec des pigments végétaux."
    },
    {
        "id": 2,
        "nom": "Tabriz Nuit",
        "origine": "Tabriz, Iran",
        "matiere": "Laine fine sur chaîne coton",
        "dimensions": "170 × 240 cm",
        "noeuds": "600 000 nœuds / m²",
        "prix": "980 €",
        "prix_nombre": 980,
        "images": [
            "https://images.unsplash.com/photo-1600166898405-da9535204843?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1583847268964-b28dc8f51f92?auto=format&fit=crop&w=800&q=80"
        ],
        "description": "Contraste profond entre bleu nuit et ivoire. Un tissage dense et résistant, pensé pour sublimer un salon moderne."
    },
    {
        "id": 3,
        "nom": "Kilim Nomade",
        "origine": "Shiraz, Iran",
        "matiere": "100 % pure laine vierge",
        "dimensions": "150 × 200 cm",
        "noeuds": "Tissage plat artisanal",
        "prix": "490 €",
        "prix_nombre": 490,
        "images": [
            "https://images.unsplash.com/photo-1594040226829-7f251ab46d80?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1513694203232-719a280e022f?auto=format&fit=crop&w=800&q=80"
        ],
        "description": "Tissé à plat par les tribus Qashqai. Motifs géométriques épurés, léger, réversible et facile à intégrer dans tout intérieur."
    }
]

@app.route("/")
def accueil():
    return render_template("index.html", tapis=TAPIS)

# Route Admin pour ajouter des tapis directement depuis le web
@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":
        prix_str = request.form.get("prix")
        try:
            prix_nb = int(prix_str.replace(" ", ""))
        except:
            prix_nb = 500

        img_url = request.form.get("image")
        nouveau_tapis = {
            "id": len(TAPIS) + 1,
            "nom": request.form.get("nom"),
            "origine": request.form.get("origine"),
            "matiere": request.form.get("matiere"),
            "dimensions": request.form.get("dimensions"),
            "noeuds": request.form.get("noeuds", "Standard"),
            "prix": f"{prix_nb:,}".replace(",", " ") + " €",
            "prix_nombre": prix_nb,
            "images": [img_url] if img_url else ["https://images.unsplash.com/photo-1584285405429-136bf988919c?auto=format&fit=crop&w=800&q=80"],
            "description": request.form.get("description")
        }
        TAPIS.append(nouveau_tapis)
        return redirect(url_for('accueil'))
    
    return render_template("admin.html", tapis=TAPIS)

if __name__ == "__main__":
    app.run(debug=True)