"""
Version simplifiée pour tester le graphe sans API externe.
Utile pour comprendre la structure du graphe avant d'ajouter la visualisation cartographique.
"""

import networkx as nx
from geopy.distance import geodesic
from typing import List, Tuple

# Coordonnées réelles des points d'intérêt à Kinshasa
# Source: OpenStreetMap et données géographiques vérifiées
COORDONNEES = {
    "Rond-point Victoire": (-4.3408, 15.3139),  # Place de la Victoire, Kinshasa
    "Gare Centrale": (-4.3016, 15.3164),  # Gare Centrale de Kinshasa
    "Avenue Kasa-Vubu": (-4.3300, 15.3145),
    "Avenue du 30 Juin": (-4.3200, 15.3155),
    "Place de la Gare": (-4.3100, 15.3160),
}


def construire_graphe() -> nx.DiGraph:
    """
    Construit le graphe orienté du trajet.
    
    Returns:
        Graphe orienté NetworkX
    """
    G = nx.DiGraph()
    
    # Ajouter tous les sommets
    for nom in COORDONNEES.keys():
        G.add_node(nom)
    
    # Calculer et ajouter les arcs avec leurs poids (distances)
    def calculer_distance(point1: str, point2: str) -> float:
        return geodesic(COORDONNEES[point1], COORDONNEES[point2]).kilometers
    
    # Arcs du graphe
    arcs = [
        ("Rond-point Victoire", "Avenue Kasa-Vubu"),
        ("Avenue Kasa-Vubu", "Avenue du 30 Juin"),
        ("Avenue du 30 Juin", "Place de la Gare"),
        ("Place de la Gare", "Gare Centrale"),
        ("Rond-point Victoire", "Avenue du 30 Juin"),
        ("Rond-point Victoire", "Gare Centrale"),
    ]
    
    for origine, destination in arcs:
        distance = calculer_distance(origine, destination)
        G.add_edge(origine, destination, weight=distance)
        print(f"Arc ajouté: {origine} → {destination} (distance: {distance:.4f} km)")
    
    return G


def afficher_graphe(G: nx.DiGraph):
    """
    Affiche les informations du graphe.
    """
    print("\n" + "="*60)
    print("REPRÉSENTATION DU GRAPHE ORIENTÉ")
    print("="*60)
    
    print(f"\n📊 Statistiques:")
    print(f"   Nombre de sommets (nœuds): {G.number_of_nodes()}")
    print(f"   Nombre d'arcs (arêtes orientées): {G.number_of_edges()}")
    
    print(f"\n📍 Sommets (V):")
    for i, sommet in enumerate(G.nodes(), 1):
        coords = COORDONNEES[sommet]
        print(f"   {i}. {sommet} → ({coords[0]:.4f}, {coords[1]:.4f})")
    
    print(f"\n➡️  Arcs (E):")
    for i, (origine, destination, data) in enumerate(G.edges(data=True), 1):
        poids = data.get('weight', 0)
        print(f"   {i}. {origine} → {destination} (poids: {poids:.4f} km)")
    
    print(f"\n🎯 États:")
    print(f"   État initial (s₀): Rond-point Victoire")
    print(f"   État final (s_f): Gare Centrale")


def trouver_chemin_optimal(G: nx.DiGraph) -> List[str]:
    """
    Trouve le chemin optimal de l'état initial à l'état final.
    
    Returns:
        Liste des sommets formant le chemin optimal
    """
    try:
        chemin = nx.shortest_path(
            G,
            source="Rond-point Victoire",
            target="Gare Centrale",
            weight='weight'
        )
        return chemin
    except nx.NetworkXNoPath:
        return []


def afficher_chemin(chemin: List[str], G: nx.DiGraph):
    """
    Affiche le chemin optimal avec les détails.
    """
    if not chemin:
        print("\n❌ Aucun chemin trouvé")
        return
    
    print("\n" + "="*60)
    print("CHEMIN OPTIMAL (Algorithme de Dijkstra)")
    print("="*60)
    
    print(f"\n🛣️  Trajet:")
    for i, sommet in enumerate(chemin):
        if i < len(chemin) - 1:
            print(f"   {i+1}. {sommet}")
            print(f"      ↓")
        else:
            print(f"   {i+1}. {sommet} ✓")
    
    # Calculer la distance totale
    distance_totale = 0
    print(f"\n📏 Distances par segment:")
    for i in range(len(chemin) - 1):
        origine = chemin[i]
        destination = chemin[i + 1]
        distance = G[origine][destination]['weight']
        distance_totale += distance
        print(f"   {origine} → {destination}: {distance:.4f} km")
    
    print(f"\n📊 Distance totale: {distance_totale:.4f} km")
    print("="*60)


def main():
    """
    Fonction principale.
    """
    print("="*60)
    print("TEST SIMPLE DU GRAPHE ORIENTÉ")
    print("Rond-point Victoire → Gare Centrale")
    print("="*60)
    
    # Construire le graphe
    print("\n🔨 Construction du graphe...")
    G = construire_graphe()
    
    # Afficher les informations
    afficher_graphe(G)
    
    # Trouver le chemin optimal
    print("\n🔍 Recherche du chemin optimal...")
    chemin = trouver_chemin_optimal(G)
    
    # Afficher le chemin
    afficher_chemin(chemin, G)
    
    # Afficher toutes les possibilités de chemins
    print("\n" + "="*60)
    print("TOUS LES CHEMINS POSSIBLES")
    print("="*60)
    
    try:
        tous_chemins = list(nx.all_simple_paths(
            G,
            source="Rond-point Victoire",
            target="Gare Centrale"
        ))
        
        print(f"\n📋 Nombre de chemins possibles: {len(tous_chemins)}")
        for i, chemin_possible in enumerate(tous_chemins, 1):
            distance = sum(
                G[chemin_possible[j]][chemin_possible[j+1]]['weight']
                for j in range(len(chemin_possible) - 1)
            )
            print(f"\n   Chemin {i}: {' → '.join(chemin_possible)}")
            print(f"   Distance: {distance:.4f} km")
    except Exception as e:
        print(f"Erreur: {e}")


if __name__ == "__main__":
    main()

