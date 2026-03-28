<div align="center">

# 🏥 De la donnée brute à la décision : coûts et séjours hospitaliers

**Dataviz interactive · Analyse statistique · Machine Learning (régression)**

[![Python](https://img.shields.io/badge/Python-3-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data-150458?style=flat&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?style=flat&logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![Plotly](https://img.shields.io/badge/Plotly-Express-3F4F75?style=flat&logo=plotly&logoColor=white)](https://plotly.com/python/plotly-express/)

*Projet portfolio — données d’hospitalisation (synthétiques) · pipeline reproductible dans Jupyter*

</div>

---

## En bref — pour les recruteurs

| | |
|:---|:---|
| **Problème traité** | Comprendre **qui coûte cher**, **pourquoi**, et **estimer le coût** d’un séjour avant arbitrage budgétaire. |
| **Livrable** | Notebook d’analyse complet + **graphiques interactifs** (Plotly) + **3 modèles** comparés (linéaire, Random Forest, Gradient Boosting). |
| **Résultat clé** | **R² ≈ 0,82** sur le jeu de test — le modèle **explique ~82 % de la variance** du coût avec les variables choisies. |
| **Insight métier** | **Durée de séjour** et **parcours de soins** (maladie, traitement, service) structurent les montants ; corrélation **séjour × coût ≈ 0,91**. |

**Compétences mises en avant :** EDA rigoureuse, agrégations & corrélations, visualisation orientée décision, **prétraitement sklearn** (`ColumnTransformer`, `OneHotEncoder`), **pipelines** reproductibles, **métriques de régression** (MAE, RMSE, R²), **interprétation** (importances de variables).

---

## Table des matières

- [Pourquoi ce projet ?](#-pourquoi-ce-projet--lhistoire)
- [Ce que j’ai construit](#-ce-que-jai-construit)
- [Données](#-données)
- [Analyse exploratoire](#-analyse-exploratoire-eda)
- [Insights & impact métier](#-insights--impact-métier)
- [Analyse des coûts](#-analyse-des-coûts)
- [Machine Learning](#-machine-learning)
- [Importance des variables](#-importance-des-variables)
- [Stack & fichiers](#-stack--fichiers-du-dépôt)
- [Lancer le projet](#-lancer-le-projet)
- [Pistes d’amélioration](#-pistes-damélioration)
- [Auteur](#-auteur)

---

# 🎬 Pourquoi ce projet — l’histoire

Les établissements de santé doivent jongler entre **qualité des soins**, **saturation des lits** et **maîtrise des dépenses**. Sans données structurées et sans modèles simples, on réagit **après coup** ; avec une chaîne **EDA → visualisation → prédiction**, on peut **prioriser** les services, les pathologies et les traitements qui pèsent le plus sur le budget.

Ce dépôt raconte ce parcours sur un jeu **synthétique** mais réaliste : **500 séjours**, profils patients, services, diagnostics et coûts. L’enjeu n’est pas de remplacer un SI hospitalier, mais de montrer **comment je passe d’une question métier à des graphiques actionnables et à un modèle évalué**.

> **Fil rouge :** *« Qu’est-ce qui fait monter la facture ? Puis-je l’estimer à partir du profil du séjour ? »*

---

# 🧩 Ce que j’ai construit

1. **Un contrôle qualité data** — dimensions, types, doublons, valeurs manquantes (ici : **0** manquant, **0** doublon).  
2. **Une galerie d’analyses visuelles** — répartition des patients (âge, sexe, service, maladies, traitements), **durées** et **coûts** par segment, relations **âge–séjour** et **séjour–coût**.  
3. **Une comparaison de modèles** — même prétraitement, même split (**80 / 20**, `random_state=42`), métriques alignées pour un choix **argumenté**.  
4. **Une lecture « impact »** — quelles variables **expliquent** le plus le coût (importances agrégées Random Forest).

---

# 🎯 Objectifs

- Explorer et **qualifier** les données hospitalières  
- **Visualiser** les distributions et les écarts entre segments  
- **Relier** durée de séjour, pathologie, traitement et **coût**  
- **Entraîner et comparer** des modèles de **régression** sur le coût  

---

# 📂 Données

| Fichier | `hospital_data.csv` (séparateur `;`) |
|:--------|:-------------------------------------|
| Volume | **500** lignes × **10** colonnes |
| Qualité (notebook) | **Aucune** valeur manquante, **aucun** doublon |

| Variable | Description |
|:---------|:------------|
| **PatientID** | Identifiant (hors modèle) |
| **Age** | Âge |
| **Sexe** | `M` / `F` |
| **Departement** | Service (Cardiologie, Oncologie, etc.) |
| **Maladie** | Diagnostic principal |
| **DureeSejour** | Jours |
| **Cout** | Coût total (entier) |
| **Traitement** | Ex. Chirurgie, Médication |
| **DateAdmission** / **DateSortie** | Chaînes `JJ/MM/AAAA` |

**Modélisation actuelle :** prédicteurs = `Age`, `Sexe`, `Departement`, `Maladie`, `Traitement`, `DureeSejour` → cible = **`Cout`**. Les dates ne sont pas encore exploitées comme features.

---

# 🔍 Analyse exploratoire (EDA)

- **Chargement** avec le bon séparateur, audit **types / nulls / doublons**.  
- **Plotly Express** : histogrammes, barres, camembert, nuages de points, boîtes — graphiques **interactifs** adaptés à une démo portfolio ou une présentation.  
- **Chiffres clés (notebook) :**  
  - Durée moyenne de séjour **≈ 7,95 jours** (~**8**), écart-type **≈ 4,21** jours.  
  - Corrélation **Âge × DureeSejour ≈ -0,037** → peu de lien linéaire dans cet échantillon.  
  - Corrélation **DureeSejour × Cout ≈ 0,906** → **lien très fort** : la durée est un **levier direct** du coût observé.  
  - Coût moyen **≈ 4060,12** (unités du fichier).  

Les diagnostics les plus fréquents incluent notamment **Eczéma**, **Fracture** et **Cancer** (détail dans le notebook).

---

# 📊 Insights & impact métier

Ce n’est pas seulement « joli graphique » : chaque vue répond à une **question opérationnelle**.

| Question métier | Ce que les données suggèrent ici |
|:----------------|:-----------------------------------|
| Où concentrer l’attention sur le budget ? | **Oncologie** et **Gériatrie** : **coûts moyens** les plus élevés ; écarts notables vs **Cardiologie** (~3843 vs ~4306 / ~4222 sur ce fichier). |
| Quelles pathologies tirent la facture ? | Moyennes élevées pour **Alzheimer**, **Infarctus**, **Fracture** ; **Cancer** au milieu du spectre sur ce jeu. |
| Qu’est-ce qui allonge les séjours ? | Analyse des patients **au-dessus de la durée moyenne** puis **classement par maladie** — utile pour **anticipation des lits**. |
| Quel traitement coûte le plus en moyenne ? | **Radiothérapie**, **Soins spéciaux**, **Chirurgie** en tête ; **Médication** et **Antibiotiques** plus bas — base pour **revues de protocoles** ou **benchmarks internes**. |

**Message synthétique pour un décideur :** la **durée** et le **parcours** (maladie + traitement + service) **expliquent ensemble** une grande partie de la facture — ce sont les **bons leviers** pour des actions de **réduction de LOS** ou de **réallocation** ciblée.

---

# 💰 Analyse des coûts

- **Par département :** barres du coût moyen — **Oncologie** et **Gériatrie** dominent sur ce CSV.  
- **Par traitement :** **Radiothérapie** et **Soins spéciaux** mènent le classement des moyennes.  
- **Durée vs coût :** la corrélation **~0,906** renforce l’idée que **chaque jour supplémentaire** se traduit mécaniquement par une **pression sur le coût** dans ce jeu de données.

---

# 🤖 Machine Learning

## Problème

**Régression** — prédire le **coût** (`Cout`) à partir du contexte du séjour.

## Modèles

| Modèle | Paramètres notables |
|:-------|:--------------------|
| Régression linéaire | Baseline interprétable |
| Random Forest | `n_estimators=120`, `max_depth=12`, `random_state=42` |
| Gradient Boosting | `n_estimators=120`, `max_depth=4`, `random_state=42` |

## Méthodologie (reproductible)

1. Features listées ci-dessus · cible **`Cout`**  
2. **`ColumnTransformer`** : numériques en passthrough · catégorielles en **`OneHotEncoder(handle_unknown="ignore")`**  
3. **`Pipeline`** sklearn : prétraitement + estimateur  
4. **Split** 80 % / 20 %, **`random_state=42`**  
5. **MAE**, **RMSE**, **R²** sur le **test**

## Résultats (test — valeurs du notebook exécuté)

| Modèle | MAE ↓ | RMSE ↓ | R² ↑ |
|:-------|------:|-------:|-----:|
| **Régression linéaire** | 792,098 | **1016,211** | **0,817** |
| **Random Forest** | **775,188** | 1035,192 | 0,810 |
| **Gradient Boosting** | 784,517 | 1034,882 | 0,811 |

**Lecture recruteur / tech lead :**  
- **Meilleure capacité d’ajustement globale (R², RMSE) : régression linéaire** sur ce split.  
- **Meilleure erreur moyenne en valeur absolue (MAE) : Random Forest** — utile si l’on privilégie l’erreur « euro par euro ».  
- Les **trois modèles** restent dans une **fourchette R² ~0,81**, ce qui montre une **signal fort** dans les features et un **prétraitement cohérent**.

---

# 📈 Importance des variables

Agrégation des importances **Random Forest** par **groupe de variable** (somme des colonnes one-hot) :

| Variable | Importance agrégée |
|:---------|-------------------:|
| **DureeSejour** | **0,833** |
| Age | 0,050 |
| Maladie | 0,037 |
| Traitement | 0,037 |
| Departement | 0,035 |
| Sexe | 0,008 |

**À retenir :** **~83 %** de l’importance « arbre » est portée par la **durée** — cohérent avec la corrélation séjour–coût. Le reste capture la **complexité clinico-organisationnelle** (pathologie, traitement, service).

---

# 🛠️ Stack & fichiers du dépôt

| Techno | Usage |
|:-------|:------|
| **Python** | Orchestration |
| **Pandas** | Manipulation & agrégations |
| **Plotly Express** | **Toutes** les viz du notebook principal *(pas Matplotlib / Seaborn dans ce repo)* |
| **scikit-learn** | Pipelines, encodage, modèles, métriques |
| **Jupyter** | `data_viz_medical.ipynb` |

| Fichier / dossier | Rôle |
|:------------------|:-----|
| `data_viz_medical.ipynb` | **Cœur du projet** — EDA + ML |
| `hospital_data.csv` | Données |
| `requirements.txt` | Dépendances principales |
| `genere_rapport/notebook_to_rapport.py` | Export HTML « rapport » (nécessite **`nbconvert`** + **`beautifulsoup4`**, non listés dans `requirements.txt`) |
| `rapport/data_viz_medical.html` | Exemple d’export statique |

---

# 🚀 Lancer le projet

```bash
git clone <URL_DU_DEPOT>
cd <dossier_du_projet>
python -m venv .venv
source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -r requirements.txt
```

Puis ouvrir **`data_viz_medical.ipynb`** et exécuter toutes les cellules (le CSV doit rester **au même répertoire** que le notebook).  
Les modèles sont **entraînés à la volée** — aucun `.pkl` versionné.

---

# 💡 Pistes d’amélioration

- **Métier :** cibler les **longs séjours** par maladie/service et les **traitements à forte moyenne** pour des **plans d’action** (parcours, médiation thérapeutique, sortie anticipée).  
- **Data science :** features **calendaires**, validation croisée, tuning d’hyperparamètres, modèles **régularisés**, garde-fous **fuite de données**.  
- **Ingénierie :** versions **épinglées** dans `requirements.txt`, CI légère pour **exécution notebook**, intégration des deps **nbconvert / beautifulsoup4** si le rapport HTML est standard.

---

# 📌 En une phrase

**J’ai transformé des lignes de séjours hospitaliers en récits visuels et en un modèle qui explique ~82 % de la variance du coût — en isolant la durée de séjour comme levier numéro un, puis le contexte clinique et organisationnel.**

---

# 👤 Auteur

**Kokou Godwin TCHAKPANA**  
Ingénieur logiciel · Data Analyst junior  

📧 [kokougodwin20@gmail.com](mailto:kokougodwin20@gmail.com)

---

<div align="center">

*Portfolio data — merci d’avoir parcouru le projet. N’hésitez pas à ouvrir une issue ou à me contacter pour échanger.*

</div>
