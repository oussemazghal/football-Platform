import os
import glob

def exporter_contenu_complet():
    # Chemin racine de ton projet
    dossier_racine = r"C:\Users\pc\Downloads\default_25_11_09_02_02_40 (1)\default_25_11_09_02_02_40"
    
    # Fichier de sortie
    fichier_sortie = os.path.join(dossier_racine, "CONTENU_COMPLET_PROJET.txt")
    
    # Extensions de fichiers à inclure (ajuste selon tes besoins)
    extensions_inclure = [
        '*.py', '*.ts', '*.tsx', '*.js', '*.jsx', '*.json', 
        '*.txt', '*.md', '*.yml', '*.yaml', '*.env', '*.config',
        '*.sql', '*.graphql', '*.gql', '*.css', '*.html'
    ]
    
    print(f"📁 Début de l'export depuis: {dossier_racine}")
    print(f"💾 Fichier de sortie: {fichier_sortie}")
    
    # Supprimer le fichier s'il existe déjà
    if os.path.exists(fichier_sortie):
        os.remove(fichier_sortie)
        print("🗑️  Ancien fichier supprimé")
    
    # Compteurs
    total_fichiers = 0
    total_erreurs = 0
    
    with open(fichier_sortie, "w", encoding="utf-8", errors="ignore") as sortie:
        # En-tête du fichier
        sortie.write("=" * 80 + "\n")
        sortie.write("📦 CONTENU COMPLET DU PROJET FOOTBALL DATA INTELLIGENCE\n")
        sortie.write("=" * 80 + "\n\n")
        
        # Parcourir tous les fichiers avec les extensions spécifiées
        for extension in extensions_inclure:
            pattern = os.path.join(dossier_racine, "**", extension)
            fichiers = glob.glob(pattern, recursive=True)
            
            for chemin_fichier in fichiers:
                try:
                    # Ignorer les dossiers __pycache__ et node_modules
                    if '__pycache__' in chemin_fichier or 'node_modules' in chemin_fichier:
                        continue
                        
                    # Lire le contenu du fichier
                    with open(chemin_fichier, "r", encoding="utf-8", errors="ignore") as f:
                        contenu = f.read()
                    
                    # Écrire dans le fichier de sortie
                    nom_relatif = os.path.relpath(chemin_fichier, dossier_racine)
                    sortie.write("\n" + "=" * 60 + "\n")
                    sortie.write(f"📄 FICHIER: {nom_relatif}\n")
                    sortie.write("=" * 60 + "\n\n")
                    sortie.write(contenu)
                    sortie.write("\n\n")
                    
                    total_fichiers += 1
                    print(f"✅ Exporté: {nom_relatif}")
                    
                except Exception as e:
                    total_erreurs += 1
                    sortie.write(f"\n❌ ERREUR avec le fichier: {chemin_fichier}\n")
                    sortie.write(f"   Message d'erreur: {str(e)}\n\n")
                    print(f"❌ Erreur avec: {chemin_fichier} - {e}")
        
        # Pied de page avec statistiques
        sortie.write("\n" + "=" * 80 + "\n")
        sortie.write(f"📊 STATISTIQUES: {total_fichiers} fichiers exportés, {total_erreurs} erreurs\n")
        sortie.write("=" * 80 + "\n")
    
    print(f"\n🎉 Export terminé!")
    print(f"📊 Fichiers exportés: {total_fichiers}")
    print(f"❌ Erreurs: {total_erreurs}")
    print(f"💾 Fichier créé: {fichier_sortie}")

if __name__ == "__main__":
    exporter_contenu_complet()