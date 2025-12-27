"""
Version alternative utilisant OpenRouteService si OSRM ne fonctionne pas.
Nécessite une clé API gratuite : https://openrouteservice.org/
"""

import folium
import networkx as nx
import requests
from typing import List, Tuple
from geopy.distance import geodesic

# Configuration OpenRouteService
# Obtenez votre clé gratuite sur https://openrouteservice.org/
ORS_API_KEY = "VOTRE_CLE_API_ICI"  # Remplacez par votre clé
ORS_BASE_URL = "https://api.openrouteservice.org/v2/directions/driving-car"

# Coordonnées réelles des points d'intérêt à Kinshasa
# Source: OpenStreetMap et données géographiques vérifiées
COORDONNEES = {
    "Rond-point Victoire": (-4.3408, 15.3139),  # Place de la Victoire, Kinshasa
    "Gare Centrale": (-4.3016, 15.3164),  # Gare Centrale de Kinshasa
    "Avenue Kasa-Vubu": (-4.3300, 15.3145),
    "Avenue du 30 Juin": (-4.3200, 15.3155),
    "Place de la Gare": (-4.3100, 15.3160),
}


class GrapheTrajetAlternative:
    """
    Version alternative utilisant OpenRouteService.
    """
    
    def __init__(self, etat_initial: str, etat_final: str):
        self.etat_initial = etat_initial
        self.etat_final = etat_final
        self.graphe = nx.DiGraph()
        self.coordonnees = {}
        
    def ajouter_sommet(self, nom: str, coordonnees: Tuple[float, float]):
        self.graphe.add_node(nom)
        self.coordonnees[nom] = coordonnees
        
    def ajouter_arc(self, origine: str, destination: str, poids: float = 1.0):
        if origine in self.graphe and destination in self.graphe:
            self.graphe.add_edge(origine, destination, weight=poids)
    
    def calculer_distance(self, point1: str, point2: str) -> float:
        if point1 in self.coordonnees and point2 in self.coordonnees:
            return geodesic(self.coordonnees[point1], self.coordonnees[point2]).kilometers
        return 0.0
    
    def construire_graphe_complet(self):
        for nom, coords in COORDONNEES.items():
            self.ajouter_sommet(nom, coords)
        
        self.ajouter_arc(
            "Rond-point Victoire",
            "Avenue Kasa-Vubu",
            self.calculer_distance("Rond-point Victoire", "Avenue Kasa-Vubu")
        )
        
        self.ajouter_arc(
            "Avenue Kasa-Vubu",
            "Avenue du 30 Juin",
            self.calculer_distance("Avenue Kasa-Vubu", "Avenue du 30 Juin")
        )
        
        self.ajouter_arc(
            "Avenue du 30 Juin",
            "Place de la Gare",
            self.calculer_distance("Avenue du 30 Juin", "Place de la Gare")
        )
        
        self.ajouter_arc(
            "Place de la Gare",
            "Gare Centrale",
            self.calculer_distance("Place de la Gare", "Gare Centrale")
        )
        
        self.ajouter_arc(
            "Rond-point Victoire",
            "Avenue du 30 Juin",
            self.calculer_distance("Rond-point Victoire", "Avenue du 30 Juin")
        )
        
        self.ajouter_arc(
            "Rond-point Victoire",
            "Gare Centrale",
            self.calculer_distance("Rond-point Victoire", "Gare Centrale")
        )
    
    def trouver_chemin_optimal(self) -> List[str]:
        try:
            chemin = nx.shortest_path(
                self.graphe,
                source=self.etat_initial,
                target=self.etat_final,
                weight='weight'
            )
            return chemin
        except nx.NetworkXNoPath:
            print(f"Aucun chemin trouvé entre {self.etat_initial} et {self.etat_final}")
            return []
    
    def obtenir_route_ors(self, point1: Tuple[float, float], point2: Tuple[float, float]) -> List[Tuple[float, float]]:
        """
        Obtient la route via OpenRouteService.
        """
        try:
            # Format OpenRouteService: [lon, lat]
            coordinates = [
                [point1[1], point1[0]],  # [lon, lat]
                [point2[1], point2[0]]
            ]
            
            headers = {
                'Authorization': f'Bearer {ORS_API_KEY}',
                'Content-Type': 'application/json'
            }
            
            body = {
                'coordinates': coordinates,
                'format': 'geojson'
            }
            
            response = requests.post(
                ORS_BASE_URL,
                json=body,
                headers=headers,
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                if 'features' in data and len(data['features']) > 0:
                    geometry = data['features'][0]['geometry']['coordinates']
                    # Convertir de [lon, lat] à [lat, lon] pour folium
                    route_coords = [(coord[1], coord[0]) for coord in geometry]
                    return route_coords
            else:
                print(f"Erreur API OpenRouteService: {response.status_code}")
                print(f"Réponse: {response.text}")
        except Exception as e:
            print(f"Erreur lors de la récupération de la route: {e}")
        
        # En cas d'erreur, retourner une ligne droite
        return [point1, point2]
    
    def visualiser_carte(self, chemin: List[str] = None):
        if chemin is None:
            chemin = self.trouver_chemin_optimal()
        
        if not chemin:
            print("Aucun chemin à visualiser")
            return None
        
        centre_lat = sum(coord[0] for coord in self.coordonnees.values()) / len(self.coordonnees)
        centre_lon = sum(coord[1] for coord in self.coordonnees.values()) / len(self.coordonnees)
        
        carte = folium.Map(
            location=[centre_lat, centre_lon],
            zoom_start=15,
            tiles='OpenStreetMap'
        )
        
        couleurs = {
            self.etat_initial: 'green',
            self.etat_final: 'red',
        }
        
        for sommet in self.graphe.nodes():
            coords = self.coordonnees[sommet]
            couleur = couleurs.get(sommet, 'blue')
            # Utiliser des icônes natives de Folium (plus compatibles)
            if sommet == self.etat_initial:
                icone = 'play'
            elif sommet == self.etat_final:
                icone = 'stop'
            else:
                icone = 'info-sign'
            
            folium.Marker(
                location=coords,
                popup=f"<b>{sommet}</b>",
                tooltip=sommet,
                icon=folium.Icon(color=couleur, icon=icone)
            ).add_to(carte)
        
        for i in range(len(chemin) - 1):
            point1 = self.coordonnees[chemin[i]]
            point2 = self.coordonnees[chemin[i + 1]]
            
            route_coords = self.obtenir_route_ors(point1, point2)
            
            folium.PolyLine(
                locations=route_coords,
                color='blue',
                weight=5,
                opacity=0.7,
                popup=f"Trajet: {chemin[i]} → {chemin[i+1]}"
            ).add_to(carte)
        
        legende_html = '''
        <div style="position: fixed; 
                    bottom: 50px; left: 50px; width: 200px; height: 120px; 
                    background-color: white; border:2px solid grey; z-index:9999; 
                    font-size:14px; padding: 10px">
        <h4>Légende</h4>
        <p><span style="color:green">●</span> Départ (Rond-point Victoire)</p>
        <p><span style="color:red">●</span> Arrivée (Gare Centrale)</p>
        <p><span style="color:blue">●</span> Arrêts intermédiaires</p>
        <p><span style="color:blue">━</span> Trajet</p>
        </div>
        '''
        carte.get_root().html.add_child(folium.Element(legende_html))
        
        return carte
    
    def afficher_info_graphe(self):
        print("\n" + "="*60)
        print("INFORMATIONS SUR LE GRAPHE ORIENTÉ")
        print("="*60)
        print(f"État initial: {self.etat_initial}")
        print(f"État final: {self.etat_final}")
        print(f"Nombre de sommets: {self.graphe.number_of_nodes()}")
        print(f"Nombre d'arcs: {self.graphe.number_of_edges()}")
        
        chemin = self.trouver_chemin_optimal()
        if chemin:
            print(f"\nChemin optimal: {' → '.join(chemin)}")
            distance_totale = sum(
                self.graphe[chemin[i]][chemin[i+1]]['weight']
                for i in range(len(chemin) - 1)
            )
            print(f"Distance totale: {distance_totale:.4f} km")
        print("="*60 + "\n")


def main():
    print("="*60)
    print("VERSION ALTERNATIVE - OpenRouteService")
    print("="*60)
    
    if ORS_API_KEY == "VOTRE_CLE_API_ICI":
        print("\n⚠️  ATTENTION: Vous devez configurer votre clé API OpenRouteService")
        print("   1. Allez sur https://openrouteservice.org/")
        print("   2. Créez un compte gratuit")
        print("   3. Obtenez votre clé API")
        print("   4. Remplacez ORS_API_KEY dans ce fichier\n")
        return
    
    graphe = GrapheTrajetAlternative(
        etat_initial="Rond-point Victoire",
        etat_final="Gare Centrale"
    )
    
    print("\nConstruction du graphe orienté...")
    graphe.construire_graphe_complet()
    graphe.afficher_info_graphe()
    
    chemin_optimal = graphe.trouver_chemin_optimal()
    
    if chemin_optimal:
        print(f"\nChemin optimal: {' → '.join(chemin_optimal)}")
        print("\nGénération de la carte interactive...")
        carte = graphe.visualiser_carte(chemin_optimal)
        
        if carte:
            nom_fichier = "carte_trajet_kinshasa_alternative.html"
            carte.save(nom_fichier)
            print(f"\n✓ Carte sauvegardée dans: {nom_fichier}")


if __name__ == "__main__":
    main()

