# 🔧 Guide de Dépannage

## Problème 1 : ModuleNotFoundError

### Symptôme
```
ModuleNotFoundError: No module named 'folium'
```

### Solution
Installez les dépendances :

**Windows :**
```bash
pip install -r requirements.txt
```
ou double-cliquez sur `installer_dependances.bat`

**Linux/Mac :**
```bash
pip3 install -r requirements.txt
```
ou exécutez `installer_dependances.sh`

---

## Problème 2 : L'API OSRM ne répond pas

### Symptôme
```
⚠️  Erreur API OSRM: 503
⚠️  Erreur de connexion à l'API OSRM
```

### Solution
Le code utilisera automatiquement des lignes droites entre les points. Pour une meilleure précision :

1. Utilisez `trajet_kinshasa_alternative.py`
2. Obtenez une clé API gratuite sur https://openrouteservice.org/
3. Modifiez `ORS_API_KEY` dans le fichier

---

## Problème 3 : La carte ne s'affiche pas correctement

### Symptôme
- Le fichier HTML est créé mais la carte est vide
- Les marqueurs ne s'affichent pas

### Solution
1. Vérifiez que vous ouvrez le fichier HTML dans un navigateur moderne (Chrome, Firefox, Edge)
2. Vérifiez que JavaScript est activé
3. Vérifiez la console du navigateur (F12) pour les erreurs

---

## Problème 4 : Erreur avec les icônes

### Symptôme
Les icônes ne s'affichent pas sur la carte

### Solution
✅ **Corrigé !** Les icônes utilisent maintenant les icônes natives de Folium (pas FontAwesome).

---

## Problème 5 : Coordonnées incorrectes

### Symptôme
La carte ne montre pas les bons emplacements à Kinshasa

### Solution
1. Utilisez Google Maps ou OpenStreetMap pour obtenir les coordonnées exactes
2. Modifiez le dictionnaire `COORDONNEES` dans le fichier Python
3. Format : `(latitude, longitude)` - attention à l'ordre !

---

## Problème 6 : Aucun chemin trouvé

### Symptôme
```
Aucun chemin trouvé entre Rond-point Victoire et Gare Centrale
```

### Solution
Vérifiez que tous les arcs sont bien créés dans `construire_graphe_complet()`. Il doit y avoir au moins un chemin de l'état initial à l'état final.

---

## Problème 7 : Erreur PowerShell avec &&

### Symptôme
```
The token '&&' is not a valid statement separator
```

### Solution
Utilisez `;` au lieu de `&&` dans PowerShell :
```powershell
cd "chemin" ; python trajet_kinshasa.py
```

Ou exécutez les commandes séparément.

---

## Vérification Rapide

Pour vérifier que tout fonctionne :

1. **Test simple du graphe** (sans API) :
   ```bash
   python test_graphe_simple.py
   ```

2. **Test avec visualisation** :
   ```bash
   python trajet_kinshasa.py
   ```

3. **Vérifier les dépendances** :
   ```bash
   pip list | findstr "folium networkx"
   ```

---

## Besoin d'aide ?

Si le problème persiste :
1. Vérifiez que Python 3.7+ est installé : `python --version`
2. Vérifiez que pip est à jour : `python -m pip install --upgrade pip`
3. Essayez d'installer les packages un par un pour identifier le problème

