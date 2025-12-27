"""
Configuration des APIs de routage alternatives.
Utilisez ce fichier si l'API OSRM par défaut ne fonctionne pas.
"""

# Option 1: OSRM (par défaut, gratuit, sans clé API)
OSRM_CONFIG = {
    "base_url": "http://router.project-osrm.org/route/v1/driving",
    "active": True
}

# Option 2: OpenRouteService (nécessite une clé API gratuite)
# Inscrivez-vous sur https://openrouteservice.org/ pour obtenir une clé
ORS_CONFIG = {
    "base_url": "https://api.openrouteservice.org/v2/directions/driving-car",
    "api_key": "VOTRE_CLE_API_ICI",  # Remplacez par votre clé
    "active": False
}

# Option 3: GraphHopper (gratuit avec limitations)
GRAPHHOPPER_CONFIG = {
    "base_url": "https://graphhopper.com/api/1/route",
    "api_key": "VOTRE_CLE_API_ICI",  # Remplacez par votre clé
    "active": False
}

# Pour utiliser une API alternative, modifiez trajet_kinshasa.py :
# 1. Importez ce fichier : from config_api import ORS_CONFIG
# 2. Modifiez la méthode obtenir_route_osm() pour utiliser l'API choisie

