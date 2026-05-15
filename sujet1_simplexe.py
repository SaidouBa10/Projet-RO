"""
============================================================
SUJET 1 — Méthode du Simplexe
Université Libanaise Internationale en Mauritanie (LIU)
Module : Recherche Opérationnelle — Licence 2025-2026
============================================================

Problème :
    Max z = 3x1 + 4x2
    s.c.  x1 + 2x2 ≤ 8
          3x1 +  x2 ≤ 9
          x1, x2 ≥ 0

Approche : Implémentation manuelle du Simplexe + vérification avec PuLP
"""

import numpy as np
import pulp

# ============================================================
# PARTIE 1 : Implémentation manuelle du Simplexe (tableaux)
# ============================================================

def afficher_tableau(tableau, base, non_base):
    """Affiche le tableau du simplexe de manière lisible."""
    print("\n" + "="*60)
    entete = "Base\t|  " + "  ".join(f"{v:>6}" for v in non_base) + "  |   RHS"
    print(entete)
    print("-"*60)
    for i, b in enumerate(base):
        ligne = f"  {b}\t|  " + "  ".join(f"{tableau[i,j]:>6.2f}" for j in range(len(non_base)))
        ligne += f"  |  {tableau[i,-1]:>6.2f}"
        print(ligne)
    print("-"*60)
    z_ligne = "  z \t|  " + "  ".join(f"{tableau[-1,j]:>6.2f}" for j in range(len(non_base)))
    z_ligne += f"  |  {tableau[-1,-1]:>6.2f}"
    print(z_ligne)

def simplexe_manuel():
    """
    Résolution par le Simplexe manuel (méthode des tableaux).
    Max z = 3x1 + 4x2
    s.c.  x1 + 2x2 + e1 = 8
          3x1 +  x2 + e2 = 9
    Variables de base initiales : e1, e2 (variables d'écart)
    """
    print("\n" + "="*60)
    print("  MÉTHODE DU SIMPLEXE — Implémentation manuelle")
    print("="*60)
    print("\nProblème :")
    print("  Max z  = 3x1 + 4x2")
    print("  s.c.     x1 + 2x2 ≤ 8")
    print("           3x1 +  x2 ≤ 9")
    print("           x1, x2 ≥ 0\n")
    print("Mise sous forme standard (ajout variables d'écart e1, e2) :")
    print("  Max z  = 3x1 + 4x2 + 0·e1 + 0·e2")
    print("  s.c.     x1 + 2x2 + e1       = 8")
    print("           3x1 +  x2       + e2 = 9\n")

    # Colonnes : x1, x2, e1, e2, RHS
    # Ligne z   : coeff objectif négatifs (convention Max)
    tableau = np.array([
        [ 1.0,  2.0,  1.0,  0.0,  8.0],   # contrainte 1
        [ 3.0,  1.0,  0.0,  1.0,  9.0],   # contrainte 2
        [-3.0, -4.0,  0.0,  0.0,  0.0],   # ligne z (à maximiser)
    ])

    non_base = ["x1", "x2", "e1", "e2"]
    base     = ["e1", "e2"]
    iteration = 0

    afficher_tableau(tableau, base, non_base)

    while True:
        # Critère d'optimalité : ligne z sans coefficient négatif
        ligne_z = tableau[-1, :-1]
        if all(c >= -1e-9 for c in ligne_z):
            print("\n✅ Critère d'optimalité atteint — Tous les coeff. de z ≥ 0")
            break

        # Choix de la colonne pivot (plus petit coeff. négatif dans z)
        col_pivot = int(np.argmin(ligne_z))
        print(f"\n🔵 Itération {iteration+1}")
        print(f"   → Variable entrante : {non_base[col_pivot]}  (coeff z = {ligne_z[col_pivot]:.2f})")

        # Critère du minimum des ratios
        ratios = []
        for i in range(len(base)):
            if tableau[i, col_pivot] > 1e-9:
                ratios.append(tableau[i, -1] / tableau[i, col_pivot])
            else:
                ratios.append(float('inf'))

        ligne_pivot = int(np.argmin(ratios))
        print(f"   → Variable sortante : {base[ligne_pivot]}  (ratio min = {ratios[ligne_pivot]:.2f})")

        # Pivot
        pivot = tableau[ligne_pivot, col_pivot]
        tableau[ligne_pivot, :] /= pivot

        for i in range(tableau.shape[0]):
            if i != ligne_pivot:
                tableau[i, :] -= tableau[i, col_pivot] * tableau[ligne_pivot, :]

        # Mise à jour de la base
        base[ligne_pivot], non_base[col_pivot] = non_base[col_pivot], base[ligne_pivot]
        iteration += 1
        afficher_tableau(tableau, base, non_base)

    # Lecture de la solution
    print("\n" + "="*60)
    print("  SOLUTION OPTIMALE")
    print("="*60)
    solution = {}
    for var in ["x1", "x2", "e1", "e2"]:
        if var in base:
            idx = base.index(var)
            solution[var] = tableau[idx, -1]
        else:
            solution[var] = 0.0

    for var, val in solution.items():
        print(f"  {var} = {val:.4f}")
    print(f"\n  z* (valeur optimale) = {tableau[-1, -1]:.4f}")
    print(f"\n  Interprétation :")
    print(f"    x1 = {solution['x1']:.2f} unités du produit 1")
    print(f"    x2 = {solution['x2']:.2f} unités du produit 2")
    print(f"    Profit maximum = {tableau[-1,-1]:.2f} MRU")

    return solution, tableau[-1, -1]

# ============================================================
# PARTIE 2 : Vérification avec PuLP
# ============================================================

def simplexe_pulp():
    """Résolution du même problème avec la bibliothèque PuLP."""
    print("\n\n" + "="*60)
    print("  VÉRIFICATION AVEC PuLP")
    print("="*60)

    prob = pulp.LpProblem("Simplexe_RO", pulp.LpMaximize)

    x1 = pulp.LpVariable("x1", lowBound=0)
    x2 = pulp.LpVariable("x2", lowBound=0)

    # Fonction objectif
    prob += 3*x1 + 4*x2, "Profit"

    # Contraintes
    prob += x1 + 2*x2 <= 8,  "Contrainte_1"
    prob += 3*x1 + x2  <= 9, "Contrainte_2"

    prob.solve(pulp.PULP_CBC_CMD(msg=0))

    print(f"\n  Statut : {pulp.LpStatus[prob.status]}")
    print(f"  x1 = {pulp.value(x1):.4f}")
    print(f"  x2 = {pulp.value(x2):.4f}")
    print(f"  z* = {pulp.value(prob.objective):.4f}")

    # Analyse de sensibilité (dualité)
    print("\n  Analyse duale (valeurs des contraintes) :")
    for name, c in prob.constraints.items():
        print(f"    {name}: slack = {-c.constant - c.pi:.4f} | prix dual π = {c.pi}")

# ============================================================
# PARTIE 3 : Active Learning — Quiz interactif
# ============================================================

def active_learning_simplexe():
    """Activité d'active learning : quiz sur le Simplexe."""
    print("\n\n" + "="*60)
    print("  🎓 ACTIVE LEARNING — Quiz Simplexe")
    print("="*60)

    questions = [
        {
            "q": "Q1. Dans la méthode du Simplexe, comment choisit-on la variable ENTRANTE ?",
            "options": ["a) Ratio minimum", "b) Coefficient le plus négatif dans la ligne z", "c) Variable avec la plus grande valeur"],
            "rep": "b",
            "explication": "On choisit la variable avec le coefficient le plus négatif dans la ligne z (car on maximise)."
        },
        {
            "q": "Q2. Que signifie un slack (variable d'écart) nul dans la solution ?",
            "options": ["a) La contrainte est inactive", "b) La contrainte est saturée (active)", "c) Le problème est infaisable"],
            "rep": "b",
            "explication": "Si e=0, la ressource est entièrement utilisée : la contrainte est active."
        },
        {
            "q": "Q3. Si tous les coefficients de la ligne z sont ≥ 0, que conclut-on ?",
            "options": ["a) Solution dégénérée", "b) Solution non bornée", "c) Solution optimale atteinte"],
            "rep": "c",
            "explication": "C'est le critère d'optimalité du Simplexe en maximisation."
        },
    ]

    score = 0
    for i, item in enumerate(questions):
        print(f"\n{item['q']}")
        for opt in item["options"]:
            print(f"   {opt}")
        rep = input("   Votre réponse (a/b/c) : ").strip().lower()
        if rep == item["rep"]:
            print("   ✅ Correct !")
            score += 1
        else:
            print(f"   ❌ Incorrect. Bonne réponse : {item['rep']}")
        print(f"   💡 {item['explication']}")

    print(f"\n  Score final : {score}/{len(questions)}")
    if score == len(questions):
        print("  🏆 Excellent — Maîtrise parfaite du Simplexe !")
    elif score >= 2:
        print("  👍 Bien — Quelques notions à revoir.")
    else:
        print("  📚 À retravailler — Relis le cours sur le Simplexe.")

# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":
    print("\n" + "🔷"*30)
    print("  PROJET RO — SUJET 1 : Méthode du Simplexe")
    print("  LIU Mauritanie — 2025-2026")
    print("🔷"*30)

    sol, z_opt = simplexe_manuel()
    simplexe_pulp()
    active_learning_simplexe()

    print("\n\n" + "="*60)
    print("  FIN DU PROGRAMME — Sujet 1 : Simplexe")
    print("="*60)
