# Structure du Projet

## 📁 Fichiers du Projet

```
projet intelligent2/
│
├── trajet_kinshasa.py              # Programme principal (OSRM)
├── trajet_kinshasa_alternative.py   # Version alternative (OpenRouteService)
├── agent_intelligent.py             # 🤖 Démonstration d'agent intelligent (A*)
├── test_graphe_simple.py            # Test simple du graphe (sans API)
├── config_api.py                    # Configuration des APIs
│
├── requirements.txt                 # Dépendances Python
├── .gitignore                       # Fichiers à ignorer par Git
│
├── README.md                        # Documentation principale
├── DEMONSTRATION_AGENT.md           # Documentation de l'agent intelligent
├── EXEMPLE_UTILISATION.md           # Guide d'utilisation
├── DEPANNAGE.md                     # Guide de dépannage
└── STRUCTURE_PROJET.md              # Ce fichier
```

## 🎯 Fichiers Principaux

### 1. `trajet_kinshasa.py`
**Programme principal** utilisant l'API OSRM (gratuite, sans clé API).
- ✅ Recommandé pour commencer
- ✅ Aucune configuration nécessaire
- ⚠️  Dépend de la disponibilité du serveur OSRM public

### 2. `trajet_kinshasa_alternative.py`
**Version alternative** utilisant OpenRouteService.
- ✅ Plus fiable (serveur dédié)
- ⚠️  Nécessite une clé API gratuite
- 📝 Inscription sur https://openrouteservice.org/

### 3. `agent_intelligent.py` ⭐ **NOUVEAU - RECOMMANDÉ**
**Démonstration d'agent intelligent** utilisant l'algorithme A*.
- ✅ Visualisation étape par étape du processus de décision
- ✅ Comparaison avec Dijkstra
- ✅ Carte interactive montrant les nœuds explorés
- ✅ Explication pédagogique de l'intelligence artificielle
- 🎓 Parfait pour comprendre comment un agent prend des décisions

### 4. `test_graphe_simple.py`
**Version de test** sans API externe.
- ✅ Fonctionne hors ligne
- ✅ Parfait pour comprendre la structure du graphe
- ❌ Pas de visualisation cartographique

## 📚 Documentation

### `README.md`
Documentation complète avec :
- Explication pédagogique du graphe orienté
- Définition formelle
- Schéma logique
- Instructions d'utilisation

### `EXEMPLE_UTILISATION.md`
Guide pratique avec :
- Démarrage rapide
- Dépannage
- Personnalisation
- FAQ

## 🚀 Ordre d'Exécution Recommandé

1. **Comprendre le graphe** :
   ```bash
   python test_graphe_simple.py
   ```

2. **🤖 Démonstration de l'agent intelligent (RECOMMANDÉ)** :
   ```bash
   python agent_intelligent.py
   ```
   Ce programme montre comment un agent intelligent prend des décisions avec l'algorithme A*.

3. **Tester avec visualisation (OSRM)** :
   ```bash
   python trajet_kinshasa.py
   ```

4. **Si OSRM ne fonctionne pas** :
   ```bash
   # Configurez votre clé API dans trajet_kinshasa_alternative.py
   python trajet_kinshasa_alternative.py
   ```

## 📦 Dépendances

Toutes les dépendances sont listées dans `requirements.txt` :
- `folium` : Cartes interactives
- `networkx` : Manipulation de graphes
- `requests` : Appels API
- `geopy` : Calculs géographiques
- `osmnx` : Données OpenStreetMap (optionnel)

## 🎓 Pour l'Évaluation

Le projet contient :
- ✅ Modélisation formelle du graphe orienté
- ✅ Code Python fonctionnel et commenté
- ✅ **Démonstration d'agent intelligent** avec algorithme A*
- ✅ Visualisation cartographique interactive
- ✅ Documentation pédagogique complète
- ✅ Explication du lien théorie/pratique
- ✅ Coordonnées GPS réelles vérifiées (Place de la Victoire et Gare Centrale)

## 📝 Notes Importantes

- Les coordonnées GPS sont approximatives et peuvent être ajustées
- Le projet utilise des APIs gratuites (OSRM ou OpenRouteService)
- La carte générée est un fichier HTML interactif
- Le code est commenté en français pour faciliter la compréhension

