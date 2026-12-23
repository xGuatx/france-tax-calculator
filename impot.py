import tkinter as tk
from tkinter import ttk, messagebox

# Paramètres fiscaux (revenus 2025, déclarés en 2026) : à mettre à jour chaque année
SEUIL_EXON_APPRENTI = 21622  # SMIC annuel brut
TAUX_CSG_CRDS_PRIME = 0.097  # Intéressement, prime placée ou non
TAUX_SOCIAUX_CRYPTO = 0.186
TAUX_IR_PFU = 0.128
TAUX_IR_BAREME = 0.112  # Exemple de taux moyen, à adapter à votre situation

def lire_montant(entry):
    """Accepte 1500.50, 1 500,50 ou un champ vide (= 0)"""
    texte = entry.get().replace(" ", "").replace("\u202f", "").replace("\xa0", "").replace(",", ".")
    return float(texte or 0)

def calculer_impot():
    try:
        salaire = lire_montant(entry_salaire)
        prime_montant = lire_montant(entry_prime)
        prime_placee = var_prime.get()
        plus_value = lire_montant(entry_crypto_gain)
        moins_value = lire_montant(entry_crypto_loss)
        opt_bar_progressif = var_barprog.get()

        revenu_total = salaire + (0 if prime_placee else prime_montant)

        # Calcul prime d'intéressement
        if prime_placee:
            csg_prime = prime_montant * TAUX_CSG_CRDS_PRIME
            prime_net = prime_montant - csg_prime
            info_prime = (
                f"Prime placée : exonérée d'impôt\n"
                f"Soumise à 9,7 % CSG/CRDS = {csg_prime:.2f} €\n"
                f"Montant net perçu : {prime_net:.2f} €"
            )
        else:
            csg_prime = prime_montant * TAUX_CSG_CRDS_PRIME
            prime_net = prime_montant - csg_prime
            info_prime = (
                f"Prime encaissée : imposable\n"
                f"Soumise à 9,7 % CSG/CRDS = {csg_prime:.2f} €\n"
                f"Montant net perçu : {prime_net:.2f} €"
            )

        # Calcul crypto
        pv_nette = max(0, plus_value - moins_value)

        if opt_bar_progressif:
            if revenu_total <= SEUIL_EXON_APPRENTI:
                impot_crypto = pv_nette * TAUX_SOCIAUX_CRYPTO
                taux_crypto = "18,6 % (prélèvements sociaux uniquement, IR = 0 %)"
            else:
                impot_crypto = pv_nette * (TAUX_IR_BAREME + TAUX_SOCIAUX_CRYPTO)
                taux_crypto = "29,8 % (exemple : 11,2 % IR + 18,6 % prélèvements sociaux)"
        else:
            impot_crypto = pv_nette * (TAUX_IR_PFU + TAUX_SOCIAUX_CRYPTO)
            taux_crypto = "31,4 % (PFU : 12,8 % IR + 18,6 % sociaux)"

        message = (
            f"Revenu d’apprenti déclaré : {salaire:.2f} €\n"
            f"{info_prime}\n\n"
            f"Plus-value crypto nette : {pv_nette:.2f} €\n"
            f"Taux appliqué : {taux_crypto}\n"
            f"Impôt total crypto : {impot_crypto:.2f} €"
        )

        messagebox.showinfo("Simulation Fiscale Complète", message)

    except ValueError:
        messagebox.showerror("Erreur", "Veuillez entrer des montants numériques valides.")

# Interface graphique
root = tk.Tk()
root.title("Simulation Impôt - Apprenti / Crypto / Prime")

# Entrée salaire
ttk.Label(root, text="Salaire annuel brut (€)").grid(row=0, column=0, sticky="e")
entry_salaire = ttk.Entry(root)
entry_salaire.grid(row=0, column=1)

# Entrée prime
ttk.Label(root, text="Montant de la prime (€)").grid(row=1, column=0, sticky="e")
entry_prime = ttk.Entry(root)
entry_prime.insert(0, "4000")
entry_prime.grid(row=1, column=1)

# Check prime placée
var_prime = tk.BooleanVar(value=True)
ttk.Label(root, text="Prime placée (PEE / PER) ?").grid(row=2, column=0, sticky="e")
ttk.Checkbutton(root, variable=var_prime, text="Oui (décocher = encaissée)").grid(row=2, column=1, sticky="w")

# Gains crypto
ttk.Label(root, text="Gains crypto bruts (€)").grid(row=3, column=0, sticky="e")
entry_crypto_gain = ttk.Entry(root)
entry_crypto_gain.grid(row=3, column=1)

# Pertes crypto
ttk.Label(root, text="Pertes crypto (€)").grid(row=4, column=0, sticky="e")
entry_crypto_loss = ttk.Entry(root)
entry_crypto_loss.grid(row=4, column=1)

# Option PFU vs Barème
var_barprog = tk.BooleanVar(value=True)
ttk.Label(root, text="Barème progressif pour crypto ?").grid(row=5, column=0, sticky="e")
ttk.Checkbutton(root, variable=var_barprog, text="Oui (décocher = PFU 31,4 %)").grid(row=5, column=1, sticky="w")

# Bouton de calcul
ttk.Button(root, text="Calculer", command=calculer_impot).grid(row=6, column=0, columnspan=2, pady=15)

root.mainloop()

