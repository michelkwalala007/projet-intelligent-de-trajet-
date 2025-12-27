# 🎬 Guide de la Simulation Animée

## Vue d'Ensemble

Le fichier `simulation_agent.py` crée une **simulation animée interactive** où un agent intelligent suit les **vraies routes de la carte** entre le Rond-point Victoire et la Gare Centrale à Kinshasa.

## 🚀 Utilisation

### Exécution

```bash
python simulation_agent.py
```

Le programme va :
1. Construire le graphe orienté
2. Trouver le chemin optimal avec l'algorithme A*
3. Récupérer les **vraies routes** via l'API OSRM
4. Créer une carte interactive avec animation

### Ouvrir la Simulation

1. Ouvrez le fichier `simulation_agent_animee.html` dans votre navigateur
2. Attendez que la carte se charge complètement (1-2 secondes)
3. Cliquez sur le bouton **"▶️ Démarrer"** dans le panneau de contrôle (en haut à droite)

## 🎮 Contrôles de la Simulation

Le panneau de contrôle offre :

- **▶️ Démarrer** : Lance la simulation
- **⏸️ Pause** : Met en pause la simulation
- **🔄 Réinitialiser** : Remet l'agent au point de départ
- **Vitesse** : 
  - Rapide (20ms entre chaque point)
  - Normale (50ms)
  - Lente (100ms)

## 🎯 Caractéristiques

### Routes Réelles

✅ L'agent suit les **vraies routes** récupérées via l'API OSRM (OpenStreetMap)
✅ Pas de lignes droites - le trajet suit les rues réelles
✅ Plus de 100 points de coordonnées pour une animation fluide

### Animation Visuelle

- 🚗 **Marqueur animé** : L'agent est représenté par une voiture qui se déplace
- 📍 **Suivi en temps réel** : La carte suit automatiquement l'agent
- 📊 **Progression** : Affichage du pourcentage de progression et du segment actuel

### Intelligence de l'Agent

- Utilise l'**algorithme A*** pour trouver le chemin optimal
- Prend des décisions éclairées avec heuristique
- Explore efficacement l'espace de recherche

## 🔧 Dépannage

### L'animation ne démarre pas

1. **Vérifiez la console du navigateur** (F12) pour les erreurs
2. **Attendez 2-3 secondes** après le chargement de la page
3. **Actualisez la page** et réessayez

### Le marqueur ne bouge pas

1. Vérifiez que vous avez cliqué sur "Démarrer"
2. Ouvrez la console (F12) et vérifiez les messages
3. Si vous voyez "⚠️ Marqueur de l'agent non trouvé", actualisez la page

### Les routes ne s'affichent pas correctement

- L'API OSRM peut être temporairement indisponible
- Le code utilise automatiquement une route interpolée en cas d'erreur
- Pour des routes plus précises, utilisez `trajet_kinshasa_alternative.py` avec OpenRouteService

## 📊 Données de la Simulation

- **Points de route** : ~100-150 points selon la distance
- **Segments** : 3 segments principaux
- **Distance totale** : ~4.3 km
- **Temps de simulation** : ~5-10 secondes (selon la vitesse)

## 🎓 Aspect Pédagogique

Cette simulation démontre :

1. **Agent Intelligent** : Comment un agent prend des décisions et se déplace
2. **Algorithmes de recherche** : Utilisation de A* pour la planification
3. **Intégration cartographique** : Utilisation des vraies données de routage
4. **Visualisation interactive** : Animation en temps réel

## 💡 Améliorations Possibles

- Ajouter des obstacles dynamiques
- Intégrer le trafic en temps réel
- Ajouter plusieurs agents
- Visualisation 3D
- Statistiques détaillées (temps, distance, vitesse)

## 📚 Références

- [Folium Documentation](https://python-visualization.github.io/folium/)
- [Leaflet.js](https://leafletjs.com/)
- [OSRM API](http://project-osrm.org/)

