# Projet Recherche Opérationnelle — LIU Mauritanie 2025-2026

**Université Libanaise Internationale en Mauritanie (LIU)**  
Faculté des Sciences — Module : Recherche Opérationnelle (Licence)  
Responsable : Dr. EL BENANY Med Mahmoud

---

## 📚 Sujets choisis

| # | Sujet | Catégorie | Fichier |
|---|-------|-----------|---------|
| 1 | Méthode du Simplexe | Classique & Fondamental | `sujet1_simplexe.py` |
| 2 | Affectation des Étudiants aux Projets | Applications Universitaires | `sujet2_affectation.py` |
| 3 | Files d'attente en Centre Hospitalier | Problèmes Réels (RIM) ✅ | `sujet3_files_attente.py` |

---

## 🗂️ Structure du projet

```
ro_projet/
├── README.md
├── sujet1_simplexe.py        # Méthode du Simplexe (implémentation manuelle + PuLP)
├── sujet2_affectation.py     # Affectation étudiants (programmation binaire PuLP)
└── sujet3_files_attente.py   # Files d'attente M/M/1 et M/M/c (+ simulation)
```

---

## ⚙️ Installation

```bash
pip install pulp numpy scipy
```

---

## ▶️ Exécution

```bash
python sujet1_simplexe.py
python sujet2_affectation.py
python sujet3_files_attente.py
```

Chaque script inclut une section **Active Learning** interactive (quiz en console).

---

## 📖 Description des sujets

### Sujet 1 — Méthode du Simplexe
Résolution d'un problème de programmation linéaire :

**Max z = 3x₁ + 4x₂** sous les contraintes x₁ + 2x₂ ≤ 8, 3x₁ + x₂ ≤ 9, x₁,x₂ ≥ 0

- Implémentation manuelle tableau par tableau avec affichage détaillé
- Vérification par la bibliothèque **PuLP** (solveur CBC)
- Analyse duale (prix des contraintes)
- Quiz Active Learning (3 questions sur le Simplexe)

### Sujet 2 — Affectation des Étudiants aux Projets
Problème d'affectation avec 6 étudiants et 3 projets (capacité 2 chacun) :

- Formulation en **Programmation Binaire** (variables 0/1)
- Maximisation de la satisfaction totale (matrice de préférences /10)
- Comparaison avec affectation naïve → gain mesuré en %
- Mini-exercice guidé (Active Learning)

### Sujet 3 — Files d'Attente Hospitalières (RIM – Nouakchott)
Modélisation des urgences d'un centre hospitalier mauritanien :

- Modèle **M/M/1** et **M/M/c** avec formules d'Erlang
- Calcul de ρ, L, Lq, W, Wq
- **Optimisation du nombre de médecins** minimisant le coût total (serveurs + attente)
- **Simulation Monte-Carlo** (10 000 patients) pour vérification empirique
- Quiz Active Learning (contexte urgences Nouakchott)

---

## 🎓 Active Learning

Chaque script se termine par une activité pédagogique interactive :
- **Sujet 1** : Quiz 3 questions sur les règles du Simplexe
- **Sujet 2** : Exercice de résolution manuelle guidée
- **Sujet 3** : Quiz contextualisé urgences hospitalières

---

## 🛠️ Outils utilisés

- **Python 3.x**
- **PuLP** — Modélisation et résolution LP/ILP
- **NumPy** — Calculs matriciels et simulation
- **math** — Formules analytiques M/M/c

---

## 📧 Contact

Pour toute question : medmhdbennannu@gmail.com (Responsable du module)
