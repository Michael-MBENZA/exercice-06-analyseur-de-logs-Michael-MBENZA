from pathlib import Path
from datetime import datetime

def analyser_logs_serveur():
    # --- PARTIE 1 : Préparation de l'environnement ---

    fichier_source = Path("log.txt")
    
    # Vérification de l'existence pour éviter un crash
    if not fichier_source.exists():
        print(f" Erreur fatale : Le fichier source '{fichier_source}' est introuvable.")
        return

    # --- PARTIE 3 : Préparation du dossier rapports ---
    dossier_rapports = Path("rapports")
    dossier_rapports.mkdir(exist_ok=True)
    fichier_rapport = dossier_rapports / "erreurs_critiques.txt"

    compteur_erreurs = 0

    # --- PARTIE 2 : Lecture et Filtrage (Streaming) ---
    print(f" Début de l'analyse du fichier : {fichier_source.name}")
    
    try:
        with open(fichier_source, "r", encoding="utf-8") as source, \
             open(fichier_rapport, "w", encoding="utf-8") as rapport:
            
            for ligne in source:
                if "ERROR" in ligne or "CRITICAL" in ligne:
                    rapport.write(ligne)
                    compteur_erreurs += 1
            
            # --- PARTIE 4 : Bonus "Métadonnées" ---
            maintenant = datetime.now().strftime("%d/%m/%Y à %H:%M:%S")
            rapport.write("\n" + "-"*40 + "\n")
            rapport.write(f"RAPPORT GÉNÉRÉ LE : {maintenant}\n")
            rapport.write(f"NOMBRE TOTAL D'ERREURS TROUVÉES : {compteur_erreurs}\n")
            rapport.write(f"FICHIER SOURCE ANALYSÉ : {fichier_source.name}\n")
            rapport.write("-"*40 + "\n")

        print(f" Succès : {compteur_erreurs} erreurs isolées dans '{fichier_rapport}'.")

    except Exception as e:
        print(f"❌ Une erreur est survenue : {e}")

if __name__ == "__main__":
    analyser_logs_serveur()