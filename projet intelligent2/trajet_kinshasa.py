"""
Projet Académique - Modélisation d'un trajet à Kinshasa comme graphe orienté
Rond-point Victoire → Gare Centrale

Auteur: Étudiant en Intelligence Artificielle
Date: 2024
"""

import folium
import networkx as nx
import requests
from typing import List, Tuple
from geopy.distance import geodesic

# Configuration
# Utilisation d'OSRM (Open Source Routing Machine) - gratuit et basé sur OSM
OSRM_BASE_URL = "http://router.project-osrm.org/route/v1/driving"

# Coordonnées réelles des points d'intérêt à Kinshasa
# Source: OpenStreetMap et données géographiques vérifiées
COORDONNEES = {
    "Rond-point Victoire": (-4.3408, 15.3139),  # Place de la Victoire, Kinshasa
    "Gare Centrale": (-4.3016, 15.3164),  # Gare Centrale de Kinshasa
    # Arrêts intermédiaires sur le trajet
    "Avenue Kasa-Vubu": (-4.3300, 15.3145),
    "Avenue du 30 Juin": (-4.3200, 15.3155),
    "Place de la Gare": (-4.3100, 15.3160),
}


class GrapheTrajet:
    """
    Classe représentant le trajet comme un graphe orienté.
    
    Le graphe G = (V, E) où:
    - V (vertices) = ensemble des arrêts/points d'intérêt
    - E (edges) = ensemble des arcs orientés représentant les déplacements possibles
    """
    
    def __init__(self, etat_initial: str, etat_final: str):
        """
        Initialise le graphe orienté.
        
        Args:
            etat_initial: Nom de l'état initial (Rond-point Victoire)
            etat_final: Nom de l'état final (Gare Centrale)
        """
        self.etat_initial = etat_initial
        self.etat_final = etat_final
        self.graphe = nx.DiGraph()  # Graphe orienté (directed graph)
        self.coordonnees = {}
        
    def ajouter_sommet(self, nom: str, coordonnees: Tuple[float, float]):
        """
        Ajoute un sommet (nœud) au graphe.
        
        Args:
            nom: Nom du sommet (arrêt)
            coordonnees: Tuple (latitude, longitude)
        """
        self.graphe.add_node(nom)
        self.coordonnees[nom] = coordonnees
        
    def ajouter_arc(self, origine: str, destination: str, poids: float = 1.0):
        """
        Ajoute un arc orienté au graphe.
        
        Args:
            origine: Sommet d'origine
            destination: Sommet de destination
            poids: Poids de l'arc (distance, temps, etc.)
        """
        if origine in self.graphe and destination in self.graphe:
            self.graphe.add_edge(origine, destination, weight=poids)
        else:
            print(f"Attention: {origine} ou {destination} n'existe pas dans le graphe")
    
    def calculer_distance(self, point1: str, point2: str) -> float:
        """
        Calcule la distance géodésique entre deux points.
        
        Args:
            point1: Nom du premier point
            point2: Nom du deuxième point
            
        Returns:
            Distance en kilomètres
        """
        if point1 in self.coordonnees and point2 in self.coordonnees:
            return geodesic(self.coordonnees[point1], self.coordonnees[point2]).kilometers
        return 0.0
    
    def construire_graphe_complet(self):
        """
        Construit le graphe complet avec tous les arrêts possibles.
        Les arcs sont créés en fonction de la logique du trajet réel.
        """
        # Ajout de tous les sommets
        for nom, coords in COORDONNEES.items():
            self.ajouter_sommet(nom, coords)
        
        # Construction des arcs orientés selon la logique du trajet
        # Rond-point Victoire → Avenue Kasa-Vubu
        self.ajouter_arc(
            "Rond-point Victoire",
            "Avenue Kasa-Vubu",
            self.calculer_distance("Rond-point Victoire", "Avenue Kasa-Vubu")
        )
        
        # Avenue Kasa-Vubu → Avenue du 30 Juin
        self.ajouter_arc(
            "Avenue Kasa-Vubu",
            "Avenue du 30 Juin",
            self.calculer_distance("Avenue Kasa-Vubu", "Avenue du 30 Juin")
        )
        
        # Avenue du 30 Juin → Place de la Gare
        self.ajouter_arc(
            "Avenue du 30 Juin",
            "Place de la Gare",
            self.calculer_distance("Avenue du 30 Juin", "Place de la Gare")
        )
        
        # Place de la Gare → Gare Centrale
        self.ajouter_arc(
            "Place de la Gare",
            "Gare Centrale",
            self.calculer_distance("Place de la Gare", "Gare Centrale")
        )
        
        # Chemin direct alternatif: Rond-point Victoire → Avenue du 30 Juin
        self.ajouter_arc(
            "Rond-point Victoire",
            "Avenue du 30 Juin",
            self.calculer_distance("Rond-point Victoire", "Avenue du 30 Juin")
        )
        
        # Chemin direct: Rond-point Victoire → Gare Centrale (si route directe existe)
        self.ajouter_arc(
            "Rond-point Victoire",
            "Gare Centrale",
            self.calculer_distance("Rond-point Victoire", "Gare Centrale")
        )
    
    def trouver_chemin_optimal(self) -> List[str]:
        """
        Trouve le chemin optimal de l'état initial à l'état final.
        Utilise l'algorithme de Dijkstra pour trouver le plus court chemin.
        
        Returns:
            Liste des sommets formant le chemin optimal
        """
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
    
    def obtenir_route_osm(self, point1: Tuple[float, float], point2: Tuple[float, float]) -> List[Tuple[float, float]]:
        """
        Obtient la route réelle entre deux points via l'API OSRM.
        
        Args:
            point1: Coordonnées (lat, lon) du point de départ
            point2: Coordonnées (lat, lon) du point d'arrivée
            
        Returns:
            Liste de coordonnées formant la route
        """
        try:
            # Format OSRM: lon,lat (attention à l'ordre!)
            url = f"{OSRM_BASE_URL}/{point1[1]},{point1[0]};{point2[1]},{point2[0]}?overview=full&geometries=geojson"
            
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if data.get('code') == 'Ok' and len(data.get('routes', [])) > 0:
                    # Extraire les coordonnées de la route
                    geometry = data['routes'][0]['geometry']['coordinates']
                    # Convertir de [lon, lat] à [lat, lon] pour folium
                    route_coords = [(coord[1], coord[0]) for coord in geometry]
                    return route_coords
            else:
                print(f"⚠️  Erreur API OSRM: {response.status_code}")
                print("   Utilisation d'une ligne droite comme alternative")
        except requests.exceptions.RequestException as e:
            print(f"⚠️  Erreur de connexion à l'API OSRM: {e}")
            print("   Utilisation d'une ligne droite comme alternative")
            print("   💡 Astuce: Essayez trajet_kinshasa_alternative.py avec OpenRouteService")
        except Exception as e:
            print(f"⚠️  Erreur lors de la récupération de la route: {e}")
            print("   Utilisation d'une ligne droite comme alternative")
        
        # En cas d'erreur, retourner une ligne droite
        return [point1, point2]
    
    def visualiser_carte(self, chemin: List[str] = None):
        """
        Crée une carte interactive avec Folium montrant le trajet.
        
        Args:
            chemin: Liste des sommets à afficher (si None, utilise le chemin optimal)
        """
        if chemin is None:
            chemin = self.trouver_chemin_optimal()
        
        if not chemin:
            print("Aucun chemin à visualiser")
            return None
        
        # Centrer la carte sur Kinshasa
        centre_lat = sum(coord[0] for coord in self.coordonnees.values()) / len(self.coordonnees)
        centre_lon = sum(coord[1] for coord in self.coordonnees.values()) / len(self.coordonnees)
        
        # Créer la carte
        carte = folium.Map(
            location=[centre_lat, centre_lon],
            zoom_start=15,
            tiles='OpenStreetMap'
        )
        
        # Ajouter les marqueurs pour chaque sommet
        couleurs = {
            self.etat_initial: 'green',  # Vert pour le départ
            self.etat_final: 'red',      # Rouge pour l'arrivée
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
        
        # Tracer les routes entre les points du chemin
        for i in range(len(chemin) - 1):
            point1 = self.coordonnees[chemin[i]]
            point2 = self.coordonnees[chemin[i + 1]]
            
            # Obtenir la route réelle via OSRM
            route_coords = self.obtenir_route_osm(point1, point2)
            
            # Ajouter la ligne de trajet
            folium.PolyLine(
                locations=route_coords,
                color='blue',
                weight=5,
                opacity=0.7,
                popup=f"Trajet: {chemin[i]} → {chemin[i+1]}"
            ).add_to(carte)
        
        # Ajouter une légende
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
        """
        Affiche des informations sur le graphe construit.
        """
        print("\n" + "="*60)
        print("INFORMATIONS SUR LE GRAPHE ORIENTÉ")
        print("="*60)
        print(f"État initial: {self.etat_initial}")
        print(f"État final: {self.etat_final}")
        print(f"Nombre de sommets (nœuds): {self.graphe.number_of_nodes()}")
        print(f"Nombre d'arcs (arêtes orientées): {self.graphe.number_of_edges()}")
        print("\nSommets du graphe:")
        for sommet in self.graphe.nodes():
            print(f"  - {sommet}")
        print("\nArcs du graphe:")
        for origine, destination, data in self.graphe.edges(data=True):
            poids = data.get('weight', 0)
            print(f"  {origine} → {destination} (distance: {poids:.4f} km)")
        
        chemin = self.trouver_chemin_optimal()
        if chemin:
            print(f"\nChemin optimal trouvé:")
            print(" → ".join(chemin))
            distance_totale = sum(
                self.graphe[chemin[i]][chemin[i+1]]['weight']
                for i in range(len(chemin) - 1)
            )
            print(f"Distance totale: {distance_totale:.4f} km")
        print("="*60 + "\n")


def main():
    """
    Fonction principale du programme.
    """
    print("="*60)
    print("PROJET ACADÉMIQUE - MODÉLISATION D'UN TRAJET À KINSHASA")
    print("Rond-point Victoire → Gare Centrale")
    print("="*60)
    print("\n💡 Note: Ce programme utilise l'API OSRM (gratuite)")
    print("   Si l'API ne répond pas, utilisez trajet_kinshasa_alternative.py\n")
    
    # Créer le graphe orienté
    graphe = GrapheTrajet(
        etat_initial="Rond-point Victoire",
        etat_final="Gare Centrale"
    )
    
    # Construire le graphe complet
    print("\nConstruction du graphe orienté...")
    graphe.construire_graphe_complet()
    
    # Afficher les informations du graphe
    graphe.afficher_info_graphe()
    
    # Trouver le chemin optimal
    chemin_optimal = graphe.trouver_chemin_optimal()
    
    if chemin_optimal:
        print(f"\nChemin optimal calculé: {' → '.join(chemin_optimal)}")
        
        # Créer la visualisation cartographique
        print("\nGénération de la carte interactive...")
        carte = graphe.visualiser_carte(chemin_optimal)
        
        if carte:
            # Sauvegarder la carte
            nom_fichier = "carte_trajet_kinshasa.html"
            carte.save(nom_fichier)
            print(f"\n✓ Carte sauvegardée dans: {nom_fichier}")
            print("  Ouvrez ce fichier dans votre navigateur pour voir la visualisation interactive.")
        else:
            print("\n✗ Erreur lors de la création de la carte")
    else:
        print("\n✗ Aucun chemin trouvé entre les deux points")


if __name__ == "__main__":
    main()

