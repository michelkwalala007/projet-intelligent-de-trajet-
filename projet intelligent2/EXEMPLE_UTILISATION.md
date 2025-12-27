# Guide d'Utilisation - Exemples Pratiques

## 🚀 Démarrage Rapide

### 1. Installation des dépendances

```bash
pip install -r requirements.txt
```

### 2. Exécution du programme principal

```bash
python trajet_kinshasa.py
```

Le programme va :
- Construire le graphe orienté
- Calculer le chemin optimal
- Générer une carte HTML interactive

### 3. Visualisation

Ouvrez le fichier `carte_trajet_kinshasa.html` dans votre navigateur.

---

## 🔧 Si l'API OSRM ne fonctionne pas

### Option 1 : Utiliser OpenRouteService (Recommandé)

1. Créez un compte gratuit sur https://openrouteservice.org/
2. Obtenez votre clé API
3. Modifiez `trajet_kinshasa_alternative.py` :
   ```python
   ORS_API_KEY = "votre_cle_api_ici"
   ```
4. Exécutez :
   ```bash
   python trajet_kinshasa_alternative.py
   ```

### Option 2 : Utiliser uniquement les distances géodésiques

Si aucune API ne fonctionne, le code utilisera automatiquement des lignes droites entre les points (basées sur les distances géodésiques). La visualisation sera moins précise mais fonctionnelle.

---

## 📊 Comprendre les Résultats

### Structure du Graphe

Le graphe contient :
- **5 sommets** : Les arrêts du trajet
- **6 arcs** : Les chemins possibles entre les arrêts

### Chemin Optimal

L'algorithme de Dijkstra trouve le chemin avec la **distance totale minimale**.

Exemple de sortie :
```
Chemin optimal: Rond-point Victoire → Avenue du 30 Juin → Place de la Gare → Gare Centrale
Distance totale: 0.0234 km
```

---

## 🎓 Questions Fréquentes

### Q: Pourquoi certains trajets ne sont pas tracés sur la carte ?

**R:** Si l'API de routage ne répond pas, le code trace une ligne droite entre les points. C'est normal et fonctionnel pour la démonstration.

### Q: Comment ajouter plus d'arrêts ?

**R:** Modifiez le dictionnaire `COORDONNEES` dans le fichier Python et ajoutez les arcs correspondants dans `construire_graphe_complet()`.

### Q: Les coordonnées sont-elles exactes ?

**R:** Les coordonnées sont approximatives. Pour plus de précision, utilisez Google Maps ou OpenStreetMap pour obtenir les coordonnées exactes.

### Q: Puis-je utiliser ce code pour d'autres villes ?

**R:** Oui ! Il suffit de modifier les coordonnées dans `COORDONNEES` et les noms des arrêts.

---

## 📝 Personnalisation

### Modifier les coordonnées

```python
COORDONNEES = {
    "Votre Point A": (latitude, longitude),
    "Votre Point B": (latitude, longitude),
    # ...
}
```

### Ajouter des arcs personnalisés

Dans la méthode `construire_graphe_complet()`, ajoutez :

```python
self.ajouter_arc(
    "Point A",
    "Point B",
    self.calculer_distance("Point A", "Point B")
)
```

### Changer les couleurs des marqueurs

Dans `visualiser_carte()`, modifiez le dictionnaire `couleurs` :

```python
couleurs = {
    self.etat_initial: 'green',  # Couleur du départ
    self.etat_final: 'red',       # Couleur de l'arrivée
}
```

---

## 🐛 Dépannage

### Erreur : "ModuleNotFoundError"

**Solution :** Installez les dépendances :
```bash
pip install -r requirements.txt
```

### Erreur : "API OSRM ne répond pas"

**Solution :** Utilisez `trajet_kinshasa_alternative.py` avec OpenRouteService.

### La carte ne s'affiche pas

**Solution :** 
1. Vérifiez que le fichier HTML a été créé
2. Ouvrez-le dans un navigateur moderne (Chrome, Firefox, Edge)
3. Vérifiez que JavaScript est activé

---

## 📚 Ressources Utiles

- [Documentation NetworkX](https://networkx.org/documentation/stable/)
- [Documentation Folium](https://python-visualization.github.io/folium/)
- [OpenStreetMap](https://www.openstreetmap.org/)
- [OSRM Documentation](http://project-osrm.org/docs/v5.24/api/)

