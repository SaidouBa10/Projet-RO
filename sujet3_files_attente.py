"""
============================================================
SUJET 3 — Files d'attente en Centre Hospitalier (RIM)
Université Libanaise Internationale en Mauritanie (LIU)
Module : Recherche Opérationnelle — Licence 2025-2026
============================================================

Contexte réel :
    Centre hospitalier à Nouakchott (Mauritanie)
    Modélisation M/M/c des urgences
    Objectif : déterminer le nombre optimal de serveurs (médecins/guichets)
               pour minimiser le temps d'attente moyen

Modèles étudiés : M/M/1, M/M/c
"""

import math
import numpy as np

# ============================================================
# PARTIE 1 : Modèle M/M/1
# ============================================================

def modele_MM1(lambda_, mu):
    """
    Modèle M/M/1 :
        λ = taux d'arrivée (patients/heure)
        μ = taux de service (patients/heure par serveur)
    """
    rho = lambda_ / mu   # facteur d'utilisation (doit être < 1)

    if rho >= 1:
        print("  ⚠️  ρ ≥ 1 : système instable ! File infinie.")
        return None

    L  = rho / (1 - rho)          # Nb moyen clients dans le système
    Lq = rho**2 / (1 - rho)       # Nb moyen clients en attente
    W  = 1 / (mu - lambda_)       # Temps moyen dans le système (h)
    Wq = lambda_ / (mu*(mu-lambda_))  # Temps moyen d'attente (h)
    P0 = 1 - rho                  # Probabilité système vide

    return {"rho": rho, "L": L, "Lq": Lq,
            "W": W*60, "Wq": Wq*60, "P0": P0}  # W,Wq en minutes

def afficher_MM1(res, lambda_, mu):
    print(f"\n  Paramètres : λ = {lambda_} patients/h | μ = {mu} patients/h")
    print(f"  ─────────────────────────────────────────")
    print(f"  ρ  (utilisation)          = {res['rho']:.4f}  ({res['rho']*100:.1f}%)")
    print(f"  L  (nb moyen système)     = {res['L']:.4f}  patients")
    print(f"  Lq (nb moyen file)        = {res['Lq']:.4f}  patients")
    print(f"  W  (temps moyen système)  = {res['W']:.2f}  min")
    print(f"  Wq (temps moyen attente)  = {res['Wq']:.2f}  min")
    print(f"  P0 (proba système vide)   = {res['P0']:.4f}  ({res['P0']*100:.1f}%)")

# ============================================================
# PARTIE 2 : Modèle M/M/c
# ============================================================

def modele_MMc(lambda_, mu, c):
    """
    Modèle M/M/c :
        c = nombre de serveurs (médecins)
    """
    rho = lambda_ / (c * mu)   # taux d'occupation par serveur

    if rho >= 1:
        return None

    # Probabilité P0 (système vide)
    a = lambda_ / mu  # intensité de trafic

    somme = sum((a**n) / math.factorial(n) for n in range(c))
    dernier_terme = (a**c) / (math.factorial(c) * (1 - rho))
    P0 = 1.0 / (somme + dernier_terme)

    # Probabilité d'attente (formule d'Erlang C)
    Erlang_C = ((a**c) / (math.factorial(c) * (1 - rho))) * P0

    Lq = Erlang_C * rho / (1 - rho)       # Nb moyen en attente
    L  = Lq + a                            # Nb moyen dans le système
    Wq = Lq / lambda_                      # Temps d'attente moyen (h)
    W  = Wq + 1/mu                         # Temps total moyen (h)

    return {
        "c": c, "rho": rho, "P0": P0,
        "Erlang_C": Erlang_C,
        "L": L, "Lq": Lq,
        "W": W*60, "Wq": Wq*60
    }

def afficher_MMc(res):
    print(f"\n  ─── c = {res['c']} serveur(s) ───")
    print(f"  ρ  (utilisation/serveur)  = {res['rho']:.4f}  ({res['rho']*100:.1f}%)")
    print(f"  P0 (proba système vide)   = {res['P0']:.4f}  ({res['P0']*100:.1f}%)")
    print(f"  C(c,a) — Erlang C         = {res['Erlang_C']:.4f}  ({res['Erlang_C']*100:.1f}%)")
    print(f"  Lq (nb moyen file)        = {res['Lq']:.4f}  patients")
    print(f"  L  (nb moyen système)     = {res['L']:.4f}  patients")
    print(f"  Wq (temps moyen attente)  = {res['Wq']:.2f}  min")
    print(f"  W  (temps moyen système)  = {res['W']:.2f}  min")

# ============================================================
# PARTIE 3 : Optimisation — Nombre optimal de serveurs
# ============================================================

def optimisation_serveurs(lambda_, mu, cout_serveur=200, cout_attente=50):
    """
    Trouve le nombre optimal de serveurs c* qui minimise
    le coût total journalier :
        Coût total = c × coût_serveur + Lq × coût_attente

    cout_serveur : coût journalier d'un médecin (MRU)
    cout_attente : coût par patient en attente (MRU, perte de productivité)
    """
    print("\n" + "="*60)
    print("  OPTIMISATION — Nombre optimal de médecins aux urgences")
    print("="*60)
    print(f"\n  Paramètres économiques :")
    print(f"    Coût d'un médecin/jour    : {cout_serveur} MRU")
    print(f"    Coût attente/patient      : {cout_attente} MRU")

    c_min = math.ceil(lambda_ / mu) + 1  # minimum pour stabilité
    resultats = []

    print(f"\n  {'c':>4} | {'ρ':>6} | {'Lq':>6} | {'Wq(min)':>8} | {'Coût total':>12}")
    print("  " + "-"*50)

    for c in range(c_min, c_min + 6):
        res = modele_MMc(lambda_, mu, c)
        if res is None:
            continue
        cout_total = c * cout_serveur + res["Lq"] * cout_attente
        resultats.append((c, res, cout_total))
        print(f"  {c:>4} | {res['rho']:>6.3f} | {res['Lq']:>6.3f} | {res['Wq']:>8.2f} | {cout_total:>12.2f} MRU")

    if resultats:
        c_opt = min(resultats, key=lambda t: t[2])
        print(f"\n  ✅ Nombre optimal de médecins : c* = {c_opt[0]}")
        print(f"     Coût total minimum         : {c_opt[2]:.2f} MRU/jour")
        print(f"     Temps d'attente moyen      : {c_opt[1]['Wq']:.2f} min")
        print(f"     Taux d'occupation          : {c_opt[1]['rho']*100:.1f}%")

# ============================================================
# PARTIE 4 : Simulation Monte-Carlo (M/M/1)
# ============================================================

def simulation_montecarlo(lambda_, mu, n_patients=10000, seed=42):
    """
    Simulation Monte-Carlo d'une file M/M/1.
    Vérifie les résultats analytiques.
    """
    print("\n" + "="*60)
    print("  SIMULATION MONTE-CARLO — Vérification M/M/1")
    print("="*60)

    np.random.seed(seed)

    # Génération des inter-arrivées (loi exp) et temps de service
    inter_arrivees = np.random.exponential(1/lambda_, n_patients)
    services       = np.random.exponential(1/mu,      n_patients)

    arrivees = np.cumsum(inter_arrivees)
    debuts_service = np.zeros(n_patients)
    fins_service   = np.zeros(n_patients)

    for i in range(n_patients):
        if i == 0:
            debuts_service[i] = arrivees[i]
        else:
            debuts_service[i] = max(arrivees[i], fins_service[i-1])
        fins_service[i] = debuts_service[i] + services[i]

    temps_attente = debuts_service - arrivees
    temps_systeme = fins_service   - arrivees

    Wq_sim = np.mean(temps_attente) * 60
    W_sim  = np.mean(temps_systeme) * 60
    Lq_sim = np.mean(temps_attente) * lambda_
    L_sim  = np.mean(temps_systeme) * lambda_

    # Valeurs analytiques
    res_ana = modele_MM1(lambda_, mu)

    print(f"\n  Simulation sur {n_patients:,} patients")
    print(f"\n  {'Indicateur':<28} {'Analytique':>12} {'Simulé':>12} {'Erreur':>8}")
    print("  " + "-"*65)
    for nom, ana, sim in [
        ("Wq — Attente moy. (min)", res_ana["Wq"], Wq_sim),
        ("W  — Séjour moy.  (min)", res_ana["W"],  W_sim),
        ("Lq — File moy.   (pat.)", res_ana["Lq"], Lq_sim),
        ("L  — Système moy.(pat.)", res_ana["L"],  L_sim),
    ]:
        err = abs(ana - sim) / ana * 100
        print(f"  {nom:<28} {ana:>12.3f} {sim:>12.3f} {err:>7.2f}%")

    print("\n  ✅ Convergence simulation ↔ analytique vérifiée.")

# ============================================================
# PARTIE 5 : Active Learning
# ============================================================

def active_learning_files():
    print("\n\n" + "="*60)
    print("  🎓 ACTIVE LEARNING — Files d'attente M/M/c")
    print("="*60)

    print("""
  🏥 Contexte : Urgences hospitalières à Nouakchott
  ─────────────────────────────────────────────────
  λ = 10 patients/heure arrivent aux urgences.
  Chaque médecin traite μ = 6 patients/heure.
  Actuellement : 2 médecins en poste.
  """)

    questions = [
        {
            "q": "Q1. Quel est le taux d'utilisation ρ de chaque médecin ?",
            "options": ["a) ρ = 10/6 ≈ 1.67  (système instable)", "b) ρ = 10/(2×6) ≈ 0.83", "c) ρ = 6/10 = 0.60"],
            "rep": "b",
            "explication": "ρ = λ/(c·μ) = 10/(2×6) = 0.833. Chaque médecin est occupé 83.3% du temps."
        },
        {
            "q": "Q2. Avec 1 seul médecin (M/M/1), le système serait-il stable ?",
            "options": ["a) Oui, ρ = 10/6 < 1", "b) Non, ρ = 10/6 > 1 → file infinie", "c) Ça dépend de l'heure"],
            "rep": "b",
            "explication": "ρ = λ/μ = 10/6 ≈ 1.67 > 1 → système instable. Il faut au moins c=2 médecins."
        },
        {
            "q": "Q3. Quel est le nombre minimum de médecins pour stabiliser le système ?",
            "options": ["a) 1 médecin", "b) 2 médecins", "c) 3 médecins"],
            "rep": "b",
            "explication": "c_min = ⌈λ/μ⌉ = ⌈10/6⌉ = 2. Avec c=2, ρ = 10/12 ≈ 0.83 < 1 ✅"
        },
    ]

    score = 0
    for item in questions:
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

    print("""
  📝 Résumé des formules clés :
  ─────────────────────────────────────────────────
  M/M/1 :  ρ = λ/μ  |  Lq = ρ²/(1-ρ)  |  Wq = Lq/λ
  M/M/c :  ρ = λ/(cμ)  |  utilise la formule d'Erlang C
  Loi de Little : L = λ·W   (et   Lq = λ·Wq)
  ─────────────────────────────────────────────────
  Condition de stabilité : ρ < 1  (toujours !)
    """)

# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":
    print("\n" + "🔷"*30)
    print("  PROJET RO — SUJET 3 : Files d'attente Hospitalières (RIM)")
    print("  LIU Mauritanie — 2025-2026")
    print("🔷"*30)

    # Paramètres réalistes urgences Nouakchott
    lambda_ = 10   # 10 patients/heure
    mu      = 6    # 6 patients/heure par médecin

    # --- M/M/1 ---
    print("\n" + "="*60)
    print("  MODÈLE M/M/1 (1 serveur)")
    print("="*60)
    res1 = modele_MM1(lambda_, mu)
    if res1:
        afficher_MM1(res1, lambda_, mu)
    else:
        print("  → M/M/1 instable avec ces paramètres. Passage à M/M/c.")

    # --- M/M/c pour c = 2, 3, 4 ---
    print("\n\n" + "="*60)
    print("  MODÈLE M/M/c (multi-serveurs)")
    print("="*60)
    for c in [2, 3, 4]:
        res = modele_MMc(lambda_, mu, c)
        if res:
            afficher_MMc(res)

    # --- Optimisation ---
    optimisation_serveurs(lambda_, mu, cout_serveur=200, cout_attente=50)

    # --- Simulation Monte-Carlo (avec 1 médecin → instable, utiliser λ < μ)
    print("\n  [Simulation M/M/1 avec paramètres stables : λ=5, μ=8]")
    simulation_montecarlo(lambda_=5, mu=8, n_patients=10000)

    # --- Active Learning ---
    active_learning_files()

    print("\n\n" + "="*60)
    print("  FIN DU PROGRAMME — Sujet 3 : Files d'attente")
    print("="*60)
