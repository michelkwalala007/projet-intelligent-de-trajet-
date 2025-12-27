"""
Démonstration d'un Agent Intelligent pour la planification de trajet
Utilise l'algorithme A* (A-star) pour trouver le chemin optimal
avec une visualisation étape par étape du processus de décision.
"""

import folium
import networkx as nx
import heapq
from typing import List, Tuple, Dict, Set, Optional
from geopy.distance import geodesic
import time

# Coordonnées réelles à Kinshasa
COORDONNEES_REELLES = {
    "Rond-point Victoire": (-4.3408, 15.3139),  # Place de la Victoire
    "Gare Centrale": (-4.3016, 15.3164),  # Gare Centrale de Kinshasa
    "Avenue Kasa-Vubu": (-4.3300, 15.3145),
    "Avenue du 30 Juin": (-4.3200, 15.3155),
    "Place de la Gare": (-4.3100, 15.3160),
    "Boulevard Lumumba": (-4.3350, 15.3140),
    "Avenue Batetela": (-4.3250, 15.3150),
}


class AgentIntelligent:
    """
    Agent intelligent utilisant l'algorithme A* pour la planification de trajet.
    
    L'agent prend des décisions en évaluant :
    - g(n) : coût réel du chemin depuis le départ
    - h(n) : heuristique (distance à vol d'oiseau jusqu'à l'arrivée)
    - f(n) = g(n) + h(n) : fonction d'évaluation totale
    """
    
    def __init__(self, etat_initial: str, etat_final: str):
        self.etat_initial = etat_initial
        self.etat_final = etat_final
        self.graphe = nx.DiGraph()
        self.coordonnees = {}
        self.historique_decisions = []  # Pour la démonstration
        self.noeuds_explores = []  # Pour la visualisation
        
    def ajouter_sommet(self, nom: str, coordonnees: Tuple[float, float]):
        """Ajoute un sommet au graphe."""
        self.graphe.add_node(nom)
        self.coordonnees[nom] = coordonnees
        
    def ajouter_arc(self, origine: str, destination: str, poids: float = 1.0):
        """Ajoute un arc orienté au graphe."""
        if origine in self.graphe and destination in self.graphe:
            self.graphe.add_edge(origine, destination, weight=poids)
    
    def calculer_distance(self, point1: str, point2: str) -> float:
        """Calcule la distance géodésique entre deux points."""
        if point1 in self.coordonnees and point2 in self.coordonnees:
            return geodesic(self.coordonnees[point1], self.coordonnees[point2]).kilometers
        return 0.0
    
    def heuristique(self, noeud: str) -> float:
        """
        Fonction heuristique : distance à vol d'oiseau jusqu'à l'objectif.
        Cette fonction est admissible (ne surestime jamais le coût réel).
        """
        return self.calculer_distance(noeud, self.etat_final)
    
    def construire_graphe_complet(self):
        """Construit le graphe complet avec tous les arrêts possibles."""
        # Ajouter tous les sommets
        for nom, coords in COORDONNEES_REELLES.items():
            self.ajouter_sommet(nom, coords)
        
        # Construire les arcs selon la logique du trajet réel
        arcs = [
            ("Rond-point Victoire", "Avenue Kasa-Vubu"),
            ("Rond-point Victoire", "Boulevard Lumumba"),
            ("Avenue Kasa-Vubu", "Avenue du 30 Juin"),
            ("Boulevard Lumumba", "Avenue Batetela"),
            ("Avenue Batetela", "Avenue du 30 Juin"),
            ("Avenue du 30 Juin", "Place de la Gare"),
            ("Place de la Gare", "Gare Centrale"),
            ("Rond-point Victoire", "Avenue du 30 Juin"),  # Chemin alternatif
        ]
        
        for origine, destination in arcs:
            distance = self.calculer_distance(origine, destination)
            self.ajouter_arc(origine, destination, distance)
    
    def algorithme_astar(self, afficher_progression: bool = True) -> Tuple[List[str], Dict]:
        """
        Implémente l'algorithme A* pour trouver le chemin optimal.
        
        Returns:
            Tuple contenant (chemin_optimal, informations_detaillees)
        """
        # Initialisation
        open_set = []  # File de priorité (heap)
        heapq.heappush(open_set, (0, self.etat_initial))
        
        came_from: Dict[str, Optional[str]] = {}
        g_score: Dict[str, float] = {self.etat_initial: 0.0}
        f_score: Dict[str, float] = {self.etat_initial: self.heuristique(self.etat_initial)}
        
        explored = set()
        decisions = []
        
        if afficher_progression:
            print("\n" + "="*60)
            print("🧠 DÉMONSTRATION DE L'AGENT INTELLIGENT (Algorithme A*)")
            print("="*60)
            print(f"État initial: {self.etat_initial}")
            print(f"État final: {self.etat_final}")
            print("\n📊 Processus de décision étape par étape:\n")
        
        iteration = 0
        
        while open_set:
            iteration += 1
            current_f, current = heapq.heappop(open_set)
            
            if current in explored:
                continue
                
            explored.add(current)
            self.noeuds_explores.append(current)
            
            if afficher_progression:
                h_val = self.heuristique(current)
                g_val = g_score.get(current, float('inf'))
                print(f"Étape {iteration}: Exploration de '{current}'")
                print(f"  → Coût réel (g): {g_val:.4f} km")
                print(f"  → Heuristique (h): {h_val:.4f} km")
                print(f"  → Évaluation totale (f = g + h): {current_f:.4f} km")
            
            # Objectif atteint ?
            if current == self.etat_final:
                # Reconstruire le chemin
                chemin = []
                node = current
                while node is not None:
                    chemin.append(node)
                    node = came_from.get(node)
                chemin.reverse()
                
                if afficher_progression:
                    print(f"\n✅ Objectif atteint en {iteration} itérations !")
                    print(f"   Chemin optimal trouvé: {' → '.join(chemin)}")
                
                info = {
                    'chemin': chemin,
                    'iterations': iteration,
                    'noeuds_explores': list(explored),
                    'g_score': g_score,
                    'f_score': f_score,
                    'decisions': decisions
                }
                return chemin, info
            
            # Explorer les voisins
            if current in self.graphe:
                for neighbor in self.graphe.neighbors(current):
                    if neighbor in explored:
                        continue
                    
                    # Calculer le coût du chemin jusqu'à ce voisin
                    tentative_g_score = g_score[current] + self.graphe[current][neighbor]['weight']
                    
                    if neighbor not in g_score or tentative_g_score < g_score[neighbor]:
                        # Ce chemin vers neighbor est meilleur
                        came_from[neighbor] = current
                        g_score[neighbor] = tentative_g_score
                        f_score[neighbor] = tentative_g_score + self.heuristique(neighbor)
                        
                        heapq.heappush(open_set, (f_score[neighbor], neighbor))
                        
                        if afficher_progression:
                            decision = f"  → Considère '{neighbor}' (f={f_score[neighbor]:.4f})"
                            decisions.append(decision)
                            print(decision)
            
            if afficher_progression and iteration < 10:  # Limiter l'affichage
                print()
        
        # Aucun chemin trouvé
        if afficher_progression:
            print("\n❌ Aucun chemin trouvé")
        return [], {}
    
    def comparer_algorithme(self):
        """
        Compare A* avec Dijkstra pour montrer l'efficacité de l'heuristique.
        """
        print("\n" + "="*60)
        print("📊 COMPARAISON DES ALGORITHMES")
        print("="*60)
        
        # Algorithme A*
        print("\n1️⃣  Algorithme A* (avec heuristique):")
        start_time = time.time()
        chemin_astar, info_astar = self.algorithme_astar(afficher_progression=False)
        time_astar = time.time() - start_time
        print(f"   Temps: {time_astar*1000:.2f} ms")
        print(f"   Itérations: {info_astar.get('iterations', 0)}")
        print(f"   Nœuds explorés: {len(info_astar.get('noeuds_explores', []))}")
        
        # Algorithme de Dijkstra
        print("\n2️⃣  Algorithme de Dijkstra (sans heuristique):")
        start_time = time.time()
        try:
            chemin_dijkstra = nx.shortest_path(
                self.graphe,
                source=self.etat_initial,
                target=self.etat_final,
                weight='weight'
            )
            time_dijkstra = time.time() - start_time
            print(f"   Temps: {time_dijkstra*1000:.2f} ms")
            print(f"   Chemin: {' → '.join(chemin_dijkstra)}")
        except:
            print("   Aucun chemin trouvé")
        
        print("\n💡 L'algorithme A* est plus efficace car il utilise une heuristique")
        print("   pour guider la recherche vers l'objectif, évitant d'explorer")
        print("   des chemins non prometteurs.")
        print("="*60)
    
    def visualiser_agent(self, chemin: List[str], info: Dict):
        """
        Crée une visualisation interactive montrant le processus de décision de l'agent.
        """
        if not chemin:
            print("Aucun chemin à visualiser")
            return None
        
        # Centrer la carte
        centre_lat = sum(coord[0] for coord in self.coordonnees.values()) / len(self.coordonnees)
        centre_lon = sum(coord[1] for coord in self.coordonnees.values()) / len(self.coordonnees)
        
        carte = folium.Map(
            location=[centre_lat, centre_lon],
            zoom_start=13,
            tiles='OpenStreetMap'
        )
        
        # Marqueurs pour tous les nœuds
        for sommet in self.graphe.nodes():
            coords = self.coordonnees[sommet]
            
            # Déterminer la couleur selon le rôle
            if sommet == self.etat_initial:
                couleur = 'green'
                icone = 'play'
            elif sommet == self.etat_final:
                couleur = 'red'
                icone = 'stop'
            elif sommet in info.get('noeuds_explores', []):
                couleur = 'orange'  # Nœuds explorés par l'agent
                icone = 'search'
            else:
                couleur = 'gray'
                icone = 'info-sign'
            
            # Popup avec informations
            popup_text = f"<b>{sommet}</b>"
            if sommet in info.get('g_score', {}):
                popup_text += f"<br>Coût (g): {info['g_score'][sommet]:.4f} km"
            if sommet in info.get('f_score', {}):
                popup_text += f"<br>Évaluation (f): {info['f_score'][sommet]:.4f} km"
            
            folium.Marker(
                location=coords,
                popup=folium.Popup(popup_text, max_width=200),
                tooltip=sommet,
                icon=folium.Icon(color=couleur, icon=icone)
            ).add_to(carte)
        
        # Tracer le chemin optimal
        for i in range(len(chemin) - 1):
            point1 = self.coordonnees[chemin[i]]
            point2 = self.coordonnees[chemin[i + 1]]
            
            folium.PolyLine(
                locations=[point1, point2],
                color='blue',
                weight=6,
                opacity=0.8,
                popup=f"Trajet: {chemin[i]} → {chemin[i+1]}"
            ).add_to(carte)
        
        # Tracer les arcs explorés (en gris clair)
        for origine, destination in self.graphe.edges():
            if origine in info.get('noeuds_explores', []) or destination in info.get('noeuds_explores', []):
                point1 = self.coordonnees[origine]
                point2 = self.coordonnees[destination]
                
                folium.PolyLine(
                    locations=[point1, point2],
                    color='lightgray',
                    weight=2,
                    opacity=0.3,
                    dashArray='5, 5'
                ).add_to(carte)
        
        # Légende améliorée
        legende_html = f'''
        <div style="position: fixed; 
                    bottom: 50px; left: 50px; width: 250px; height: 180px; 
                    background-color: white; border:2px solid grey; z-index:9999; 
                    font-size:14px; padding: 10px; border-radius: 5px;">
        <h4>🧠 Agent Intelligent - Légende</h4>
        <p><span style="color:green">●</span> Départ (État initial)</p>
        <p><span style="color:red">●</span> Arrivée (État final)</p>
        <p><span style="color:orange">●</span> Nœuds explorés par l'agent</p>
        <p><span style="color:gray">●</span> Nœuds non explorés</p>
        <p><span style="color:blue">━</span> Chemin optimal (A*)</p>
        <p><span style="color:lightgray">━</span> Arcs explorés</p>
        <hr>
        <p><small>Itérations: {info.get('iterations', 0)}</small></p>
        </div>
        '''
        carte.get_root().html.add_child(folium.Element(legende_html))
        
        return carte


def main():
    """
    Fonction principale de démonstration de l'agent intelligent.
    """
    print("="*60)
    print("🤖 DÉMONSTRATION D'AGENT INTELLIGENT")
    print("Planification de trajet avec Algorithme A*")
    print("="*60)
    
    # Créer l'agent
    agent = AgentIntelligent(
        etat_initial="Rond-point Victoire",
        etat_final="Gare Centrale"
    )
    
    # Construire le graphe
    print("\n🔨 Construction de l'environnement (graphe)...")
    agent.construire_graphe_complet()
    print(f"   ✓ {agent.graphe.number_of_nodes()} sommets créés")
    print(f"   ✓ {agent.graphe.number_of_edges()} arcs créés")
    
    # Exécuter l'algorithme A*
    chemin, info = agent.algorithme_astar(afficher_progression=True)
    
    if chemin:
        # Calculer la distance totale
        distance_totale = sum(
            agent.graphe[chemin[i]][chemin[i+1]]['weight']
            for i in range(len(chemin) - 1)
        )
        
        print(f"\n📏 Distance totale du chemin optimal: {distance_totale:.4f} km")
        
        # Comparer avec Dijkstra
        agent.comparer_algorithme()
        
        # Visualiser
        print("\n🗺️  Génération de la visualisation interactive...")
        carte = agent.visualiser_agent(chemin, info)
        
        if carte:
            nom_fichier = "carte_agent_intelligent.html"
            carte.save(nom_fichier)
            print(f"\n✅ Carte sauvegardée dans: {nom_fichier}")
            print("   Ouvrez ce fichier dans votre navigateur pour voir la démonstration.")
            print("\n💡 La carte montre:")
            print("   - Les nœuds explorés par l'agent (orange)")
            print("   - Le chemin optimal trouvé (bleu)")
            print("   - Le processus de décision de l'agent intelligent")


if __name__ == "__main__":
    main()

