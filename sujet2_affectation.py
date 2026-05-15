"""
============================================================
SUJET 2 — Affectation des Étudiants aux Projets
Université Libanaise Internationale en Mauritanie (LIU)
Module : Recherche Opérationnelle — Licence 2025-2026
============================================================

Problème :
    6 étudiants, 3 projets (capacité 2 chacun)
    Matrice de préférences (note /10 donnée par chaque étudiant)
    Objectif : maximiser la satisfaction totale
    Méthode : Programmation binaire (PuLP) + Algorithme Hongrois illustratif
"""

import numpy as np
import pulp

# ============================================================
# DONNÉES DU PROBLÈME
# ============================================================

etudiants = ["Malik", "Fatima", "Adama", "Daouda", "Med", "Mariam"]
projets   = ["Projet A\n(Simplexe)", "Projet B\n(Files)", "Projet C\n(Transport)"]

# Matrice de préférences : étudiant i donne note j au projet j (sur 10)
preferences = np.array([
    #  A   B   C
    [  9,  6,  4],   # Malik
    [  5,  8,  7],   # Fatima
    [  7,  9,  3],   # Adama
    [  6,  5,  9],   # Daouda
    [  8,  4,  6],   # Med
    [  4,  7,  8],   # Mariam
])

capacite_projet = 2   # chaque projet accepte exactement 2 étudiants
n_etudiants = len(etudiants)
n_projets   = len(projets)

# ============================================================
# PARTIE 1 : Formulation et résolution par Programmation Binaire
# ============================================================

def affectation_binaire():
    print("\n" + "="*60)
    print("  SUJET 2 — Affectation par Programmation Binaire (PuLP)")
    print("="*60)

    print("\n📋 Matrice des préférences (note /10) :")
    print(f"{'':>10}", end="")
    for p in ["Proj.A", "Proj.B", "Proj.C"]:
        print(f"  {p:>6}", end="")
    print()
    print("-"*40)
    for i, e in enumerate(etudiants):
        print(f"  {e:<10}", end="")
        for j in range(n_projets):
            print(f"  {preferences[i,j]:>6}", end="")
        print()

    # Modèle PL binaire
    prob = pulp.LpProblem("Affectation_Etudiants", pulp.LpMaximize)

    # Variables : x[i][j] = 1 si étudiant i affecté au projet j
    x = [[pulp.LpVariable(f"x_{etudiants[i]}_{j}", cat="Binary")
          for j in range(n_projets)]
         for i in range(n_etudiants)]

    # Fonction objectif : maximiser la satisfaction totale
    prob += pulp.lpSum(
        preferences[i, j] * x[i][j]
        for i in range(n_etudiants)
        for j in range(n_projets)
    ), "Satisfaction_totale"

    # Contrainte 1 : chaque étudiant est affecté à exactement 1 projet
    for i in range(n_etudiants):
        prob += pulp.lpSum(x[i][j] for j in range(n_projets)) == 1, \
               f"Un_projet_par_etudiant_{etudiants[i]}"

    # Contrainte 2 : chaque projet reçoit exactement capacite_projet étudiants
    for j in range(n_projets):
        prob += pulp.lpSum(x[i][j] for i in range(n_etudiants)) == capacite_projet, \
               f"Capacite_projet_{j}"

    prob.solve(pulp.PULP_CBC_CMD(msg=0))

    print(f"\n  ✅ Statut : {pulp.LpStatus[prob.status]}")
    print(f"  🎯 Satisfaction totale maximale : {pulp.value(prob.objective):.0f} / {10*n_etudiants}")

    print("\n  📌 Affectation optimale :")
    print("-"*40)
    affectation = {}
    for j in range(n_projets):
        groupe = []
        for i in range(n_etudiants):
            if pulp.value(x[i][j]) > 0.5:
                groupe.append(etudiants[i])
                affectation[etudiants[i]] = j
        noms_projet = ["Projet A (Simplexe)", "Projet B (Files)", "Projet C (Transport)"]
        print(f"  {noms_projet[j]:<22} → {', '.join(groupe)}")

    print("\n  📊 Satisfaction individuelle :")
    print("-"*40)
    for i, e in enumerate(etudiants):
        j = affectation[e]
        noms_projet = ["Projet A", "Projet B", "Projet C"]
        print(f"  {e:<10} → {noms_projet[j]:<12}  (note donnée : {preferences[i,j]}/10)")

    return affectation

# ============================================================
# PARTIE 2 : Analyse — Comparaison avec affectation naïve
# ============================================================

def analyse_comparative(affectation_opt):
    print("\n\n" + "="*60)
    print("  ANALYSE — Comparaison avec affectation aléatoire naïve")
    print("="*60)

    # Affectation naïve : ordre alphabétique → projets dans l'ordre
    naive = {}
    ordre = list(range(n_etudiants))
    for i in ordre:
        naive[etudiants[i]] = i // capacite_projet  # 0,0,1,1,2,2

    sat_naive = sum(preferences[i, naive[etudiants[i]]] for i in range(n_etudiants))
    sat_opt   = sum(preferences[i, affectation_opt[etudiants[i]]] for i in range(n_etudiants))

    print(f"\n  Satisfaction (affectation naïve)   : {sat_naive} / {10*n_etudiants}")
    print(f"  Satisfaction (affectation optimale): {sat_opt}  / {10*n_etudiants}")
    gain = ((sat_opt - sat_naive) / sat_naive) * 100
    print(f"  Gain d'amélioration                : +{gain:.1f} %")
    print("\n  → L'optimisation améliore significativement la satisfaction globale.")

# ============================================================
# PARTIE 3 : Active Learning — Exercice guidé
# ============================================================

def active_learning_affectation():
    print("\n\n" + "="*60)
    print("  🎓 ACTIVE LEARNING — Affectation des étudiants")
    print("="*60)

    print("""
  📘 Mini-exercice à la main :
  ─────────────────────────────────────────────────────
  3 étudiants : E1, E2, E3
  2 projets   : PA (cap=2), PB (cap=1)

  Matrice de préférences :
        PA   PB
  E1  [  8,   5 ]
  E2  [  6,   9 ]
  E3  [  7,   4 ]

  ❓ Question : Quelle affectation maximise la satisfaction totale ?
  Contraintes : PA reçoit 2 étudiants, PB reçoit 1 étudiant.
    """)

    print("  Propositions :")
    print("   a) E1→PA, E2→PA, E3→PB  → Satisfaction = 8+6+4 = 18")
    print("   b) E1→PA, E2→PB, E3→PA  → Satisfaction = 8+9+7 = 24")
    print("   c) E1→PB, E2→PA, E3→PA  → Satisfaction = 5+6+7 = 18")

    rep = input("\n  Votre réponse (a/b/c) : ").strip().lower()
    if rep == "b":
        print("  ✅ Correct ! E2 va dans PB (sa préférence maximale = 9).")
        print("     E1 et E3 vont dans PA → satisfaction totale = 24 (maximum).")
    else:
        print("  ❌ Non. La bonne réponse est b).")
        print("     Il faut envoyer E2 dans PB car sa préférence y est très haute (9).")
        print("     Cela libère PA pour E1 et E3 → total = 8+9+7 = 24.")

    print("""
  💡 Leçon clé :
     L'affectation optimale n'est pas forcément intuitive.
     La programmation binaire garantit l'optimalité globale,
     même quand les préférences individuelles semblent contradictoires.
    """)

    print("\n  📝 Formulation générale du problème :")
    print("     Max  Σᵢ Σⱼ  pᵢⱼ · xᵢⱼ")
    print("     s.c. Σⱼ xᵢⱼ = 1    ∀ étudiant i   (un seul projet)")
    print("          Σᵢ xᵢⱼ = cⱼ   ∀ projet j     (capacité respectée)")
    print("          xᵢⱼ ∈ {0, 1}")

# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":
    print("\n" + "🔷"*30)
    print("  PROJET RO — SUJET 2 : Affectation des Étudiants")
    print("  LIU Mauritanie — 2025-2026")
    print("🔷"*30)

    affectation_opt = affectation_binaire()
    analyse_comparative(affectation_opt)
    active_learning_affectation()

    print("\n\n" + "="*60)
    print("  FIN DU PROGRAMME — Sujet 2 : Affectation")
    print("="*60)
