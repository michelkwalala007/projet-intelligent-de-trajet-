# Projet Académique - Modélisation d'un Trajet à Kinshasa comme Graphe Orienté

## 📋 Contexte

Ce projet a été réalisé dans le cadre d'un cours d'Intelligence Artificielle. L'objectif est de modéliser un trajet réel à Kinshasa (Rond-point Victoire → Gare Centrale) sous forme de **graphe orienté** et de le visualiser sur une carte interactive.

## 🎯 Objectifs du Projet

1. **Modéliser le trajet réel** comme un graphe orienté (représentation d'état)
2. **Utiliser OpenStreetMap** comme source de données cartographiques
3. **Fournir une visualisation claire** de type Google Maps
4. **Montrer le lien** entre la théorie (graphe) et la pratique (trajet réel)

---

## 📚 Explication Pédagogique

### Qu'est-ce qu'un Graphe Orienté ?

Un **graphe orienté** (ou **digraphe**) est une structure mathématique composée de :
- **Sommets (nœuds)** : représentent les états ou points d'intérêt
- **Arcs orientés** : représentent les transitions possibles entre les états

Dans notre cas :
- Les **sommets** sont les arrêts du trajet (Rond-point Victoire, avenues, Gare Centrale)
- Les **arcs** sont les déplacements possibles dans le sens réel de la route

### Pourquoi Modéliser un Trajet comme un Graphe ?

1. **Représentation formelle** : Le graphe permet de formaliser mathématiquement le problème
2. **Algorithmes de recherche** : On peut utiliser des algorithmes classiques (Dijkstra, A*) pour trouver le chemin optimal
3. **Visualisation** : Facilite la compréhension du trajet
4. **Extensibilité** : Facile d'ajouter de nouveaux arrêts ou chemins

---

## 🔬 Définition Formelle du Graphe

### Structure du Graphe

Soit **G = (V, E)** un graphe orienté où :

- **V** (vertices) = ensemble des sommets (arrêts)
  ```
  V = {
    "Rond-point Victoire",
    "Avenue Kasa-Vubu",
    "Avenue du 30 Juin",
    "Place de la Gare",
    "Gare Centrale"
  }
  ```

- **E** (edges) = ensemble des arcs orientés (déplacements possibles)
  ```
  E = {
    (Rond-point Victoire, Avenue Kasa-Vubu),
    (Avenue Kasa-Vubu, Avenue du 30 Juin),
    (Avenue du 30 Juin, Place de la Gare),
    (Place de la Gare, Gare Centrale),
    (Rond-point Victoire, Avenue du 30 Juin),
    (Rond-point Victoire, Gare Centrale)
  }
  ```

- **État initial** : `s₀ = "Rond-point Victoire"`
- **État final** : `s_f = "Gare Centrale"`

### Fonction de Poids

Chaque arc `(u, v) ∈ E` a un poids `w(u, v)` représentant la **distance géodésique** entre les deux points (en kilomètres).

### Problème à Résoudre

Trouver le **chemin optimal** (plus court) de `s₀` à `s_f` dans le graphe G.

**Algorithme utilisé** : Algorithme de Dijkstra (recherche du plus court chemin)

---

## 🗺️ Schéma Logique du Graphe

```
                    ┌─────────────────────┐
                    │ Rond-point Victoire │ (État initial)
                    └──────────┬──────────┘
                               │
                    ┌──────────┴──────────┐
                    │                     │
                    ▼                     ▼
        ┌───────────────────┐   ┌──────────────────┐
        │ Avenue Kasa-Vubu  │   │ Avenue du 30 Juin│
        └──────────┬────────┘   └────────┬─────────┘
                   │                     │
                   │                     │
                   └──────────┬──────────┘
                              │
                              ▼
                   ┌──────────────────┐
                   │ Place de la Gare │
                   └──────────┬───────┘
                              │
                              ▼
                   ┌──────────────────┐
                   │  Gare Centrale   │ (État final)
                   └──────────────────┘
```

**Note** : Il existe aussi un arc direct de Rond-point Victoire à Gare Centrale (non représenté dans le schéma pour la clarté).

---

## 💻 Utilisation du Code

### Prérequis

Installer les dépendances Python :

```bash
pip install -r requirements.txt
```

### Exécution

#### 1. Programme Principal (avec visualisation cartographique)

```bash
python trajet_kinshasa.py
```

Le programme va :
1. Construire le graphe orienté
2. Afficher les informations du graphe
3. Calculer le chemin optimal avec l'algorithme de Dijkstra
4. Générer une carte interactive HTML (`carte_trajet_kinshasa.html`)

#### 2. 🎬 Simulation Animée d'Agent Intelligent ⭐ **NOUVEAU - RECOMMANDÉ**

```bash
python simulation_agent.py
```

Ce programme crée une **simulation animée interactive** où l'agent suit les **vraies routes de la carte** :
- ✅ L'agent (🚗) se déplace le long des routes réelles (pas de lignes droites)
- ✅ Animation en temps réel avec contrôles (play/pause/vitesse)
- ✅ Récupération des routes via l'API OSRM (OpenStreetMap)
- ✅ Visualisation du processus de décision de l'agent
- ✅ Plus de 100 points de coordonnées pour une animation fluide

**Ouvrez `simulation_agent_animee.html` dans votre navigateur et cliquez sur "Démarrer" !**

#### 3. 🧠 Démonstration d'Agent Intelligent (Analyse)

```bash
python agent_intelligent.py
```

Ce programme démontre un **agent intelligent** utilisant l'**algorithme A*** pour la planification de trajet :
- Visualisation étape par étape du processus de décision
- Comparaison avec l'algorithme de Dijkstra
- Carte interactive montrant les nœuds explorés par l'agent
- Explication pédagogique du fonctionnement de l'agent

**Caractéristiques de l'agent intelligent :**
- Utilise une **heuristique** (distance à vol d'oiseau) pour guider la recherche
- Prend des **décisions éclairées** en évaluant f(n) = g(n) + h(n)
- Explore **moins de nœuds** que Dijkstra grâce à l'heuristique
- Montre le **processus de raisonnement** étape par étape

### Ouvrir la Visualisation

Ouvrez les fichiers HTML générés dans votre navigateur web :
- **`simulation_agent_animee.html`** ⭐ : **Simulation animée interactive** - L'agent suit les vraies routes avec animation
- `carte_trajet_kinshasa.html` : Visualisation statique du trajet
- `carte_agent_intelligent.html` : Démonstration de l'agent intelligent avec les nœuds explorés

**Pour la simulation animée :**
1. Ouvrez `simulation_agent_animee.html`
2. Attendez 2-3 secondes que la carte se charge
3. Cliquez sur **"▶️ Démarrer"** dans le panneau de contrôle (en haut à droite)
4. Observez l'agent (🚗) suivre la route réelle de la carte !

---

## 🛠️ Technologies Utilisées

- **Python 3.x** : Langage de programmation
- **NetworkX** : Bibliothèque pour la manipulation de graphes
- **Folium** : Bibliothèque pour créer des cartes interactives
- **OSRM (Open Source Routing Machine)** : API de routage gratuite basée sur OpenStreetMap
- **Geopy** : Calcul de distances géodésiques
- **OSMnx** : Récupération de données OpenStreetMap (optionnel)

---

## 🤖 Démonstration de l'Agent Intelligent

### Algorithme A* (A-star)

L'agent intelligent utilise l'algorithme A* qui combine :
- **g(n)** : Coût réel du chemin depuis le départ jusqu'au nœud n
- **h(n)** : Heuristique (distance à vol d'oiseau jusqu'à l'objectif)
- **f(n) = g(n) + h(n)** : Fonction d'évaluation totale

### Avantages de l'Agent Intelligent

1. **Efficacité** : Explore moins de nœuds que Dijkstra grâce à l'heuristique
2. **Optimalité** : Trouve toujours le chemin optimal (si l'heuristique est admissible)
3. **Transparence** : Montre le processus de décision étape par étape
4. **Adaptabilité** : Peut être étendu avec d'autres facteurs (trafic, temps, etc.)

### Exemple de Sortie

```
🧠 DÉMONSTRATION DE L'AGENT INTELLIGENT (Algorithme A*)
État initial: Rond-point Victoire
État final: Gare Centrale

Étape 1: Exploration de 'Rond-point Victoire'
  → Coût réel (g): 0.0000 km
  → Heuristique (h): 4.3436 km
  → Évaluation totale (f = g + h): 4.3436 km

✅ Objectif atteint en 5 itérations !
   Chemin optimal: Rond-point Victoire → Avenue du 30 Juin → Place de la Gare → Gare Centrale
```

## 📊 Résultats et Interprétation

### Correspondance Graphe ↔ Trajet Réel

1. **Sommets = Arrêts Physiques**
   - Chaque sommet du graphe correspond à un lieu réel à Kinshasa
   - Les coordonnées GPS réelles permettent de localiser précisément chaque point
   - **Coordonnées vérifiées** : Place de la Victoire (-4.3408, 15.3139) et Gare Centrale (-4.3016, 15.3164)

2. **Arcs = Routes Possibles**
   - Chaque arc représente une route ou un segment de route empruntable
   - La direction de l'arc respecte le sens de circulation réel

3. **Poids = Distance Réelle**
   - Le poids de chaque arc est calculé à partir des coordonnées GPS
   - L'API OSRM permet d'obtenir le trajet réel (pas juste une ligne droite)

4. **Chemin Optimal = Trajet Recommandé**
   - L'algorithme A* trouve le chemin avec la distance totale minimale
   - L'agent intelligent prend des décisions éclairées en utilisant l'heuristique
   - Ce chemin correspond au trajet le plus court (environ 4.3 km entre les deux points)

### Limitations et Améliorations Possibles

- **Temps de trajet** : Actuellement, on optimise la distance, pas le temps
- **Trafic** : Le modèle ne prend pas en compte le trafic réel
- **Arrêts multiples** : On pourrait ajouter plus d'arrêts intermédiaires
- **Modes de transport** : Le modèle actuel suppose un véhicule, mais pourrait être adapté pour les transports en commun

---

## 📝 Structure du Code

```
trajet_kinshasa.py
├── Classe GrapheTrajet
│   ├── __init__() : Initialisation du graphe
│   ├── ajouter_sommet() : Ajoute un nœud
│   ├── ajouter_arc() : Ajoute une arête orientée
│   ├── construire_graphe_complet() : Construit le graphe
│   ├── trouver_chemin_optimal() : Algorithme de Dijkstra
│   ├── obtenir_route_osm() : Récupère la route via OSRM
│   ├── visualiser_carte() : Crée la carte interactive
│   └── afficher_info_graphe() : Affiche les infos du graphe
└── main() : Fonction principale
```

---

## 🔗 API de Routage

Le projet utilise **OSRM (Open Source Routing Machine)** qui est :
- ✅ **Gratuit** et open source
- ✅ **Basé sur OpenStreetMap**
- ✅ **Sans clé API** requise
- ✅ **Disponible publiquement** : `http://router.project-osrm.org`

**Alternative** : Si OSRM ne fonctionne pas, vous pouvez utiliser :
- **OpenRouteService** (nécessite une clé API gratuite)
- **GraphHopper** (gratuit avec limitations)
- **Mapbox Directions API** (payant après un certain quota)

---

## 📄 Licence

Ce projet est réalisé dans un contexte académique. Les données cartographiques proviennent d'OpenStreetMap (licence ODbL).

---

## 👤 Auteur

Étudiant en Intelligence Artificielle - 2024

---

## 📚 Références

- [NetworkX Documentation](https://networkx.org/)
- [Folium Documentation](https://python-visualization.github.io/folium/)
- [OSRM API](http://project-osrm.org/)
- [OpenStreetMap](https://www.openstreetmap.org/)

