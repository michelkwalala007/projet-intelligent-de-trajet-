"""
Simulation Animée d'un Agent Intelligent
L'agent suit les vraies routes de la carte avec animation en temps réel.
"""

import folium
import networkx as nx
import requests
import heapq
from typing import List, Tuple, Dict, Optional
from geopy.distance import geodesic
import json

# Configuration OSRM
OSRM_BASE_URL = "http://router.project-osrm.org/route/v1/driving"

# Coordonnées réelles à Kinshasa
COORDONNEES_REELLES = {
    "Rond-point Victoire": (-4.3408, 15.3139),
    "Gare Centrale": (-4.3016, 15.3164),
    "Avenue Kasa-Vubu": (-4.3300, 15.3145),
    "Avenue du 30 Juin": (-4.3200, 15.3155),
    "Place de la Gare": (-4.3100, 15.3160),
    "Boulevard Lumumba": (-4.3350, 15.3140),
    "Avenue Batetela": (-4.3250, 15.3150),
}


class SimulationAgent:
    """
    Agent intelligent avec simulation animée suivant les vraies routes.
    """
    
    def __init__(self, etat_initial: str, etat_final: str):
        self.etat_initial = etat_initial
        self.etat_final = etat_final
        self.graphe = nx.DiGraph()
        self.coordonnees = {}
        self.routes_reelles = {}  # Cache des routes réelles
        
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
    
    def heuristique(self, noeud: str) -> float:
        return self.calculer_distance(noeud, self.etat_final)
    
    def construire_graphe_complet(self):
        for nom, coords in COORDONNEES_REELLES.items():
            self.ajouter_sommet(nom, coords)
        
        arcs = [
            ("Rond-point Victoire", "Avenue Kasa-Vubu"),
            ("Rond-point Victoire", "Boulevard Lumumba"),
            ("Avenue Kasa-Vubu", "Avenue du 30 Juin"),
            ("Boulevard Lumumba", "Avenue Batetela"),
            ("Avenue Batetela", "Avenue du 30 Juin"),
            ("Avenue du 30 Juin", "Place de la Gare"),
            ("Place de la Gare", "Gare Centrale"),
            ("Rond-point Victoire", "Avenue du 30 Juin"),
        ]
        
        for origine, destination in arcs:
            distance = self.calculer_distance(origine, destination)
            self.ajouter_arc(origine, destination, distance)
    
    def obtenir_route_reelle(self, point1: Tuple[float, float], point2: Tuple[float, float]) -> List[Tuple[float, float]]:
        """
        Récupère la route réelle via OSRM avec gestion d'erreur améliorée.
        """
        cache_key = f"{point1[0]},{point1[1]}_{point2[0]},{point2[1]}"
        
        if cache_key in self.routes_reelles:
            return self.routes_reelles[cache_key]
        
        try:
            # Format OSRM: lon,lat
            url = f"{OSRM_BASE_URL}/{point1[1]},{point1[0]};{point2[1]},{point2[0]}?overview=full&geometries=geojson"
            
            response = requests.get(url, timeout=15)
            
            if response.status_code == 200:
                data = response.json()
                if data.get('code') == 'Ok' and len(data.get('routes', [])) > 0:
                    geometry = data['routes'][0]['geometry']['coordinates']
                    route_coords = [(coord[1], coord[0]) for coord in geometry]
                    self.routes_reelles[cache_key] = route_coords
                    return route_coords
            else:
                print(f"⚠️  API OSRM: {response.status_code}")
        except Exception as e:
            print(f"⚠️  Erreur OSRM: {e}")
        
        # Fallback: créer une route interpolée (plus de points que juste 2)
        route_fallback = self._creer_route_interpolee(point1, point2)
        self.routes_reelles[cache_key] = route_fallback
        return route_fallback
    
    def _creer_route_interpolee(self, point1: Tuple[float, float], point2: Tuple[float, float], nb_points: int = 20) -> List[Tuple[float, float]]:
        """
        Crée une route interpolée avec plusieurs points pour une animation fluide.
        """
        route = []
        for i in range(nb_points + 1):
            ratio = i / nb_points
            lat = point1[0] + (point2[0] - point1[0]) * ratio
            lon = point1[1] + (point2[1] - point1[1]) * ratio
            route.append((lat, lon))
        return route
    
    def algorithme_astar(self) -> Tuple[List[str], Dict]:
        """Algorithme A* pour trouver le chemin optimal."""
        open_set = []
        heapq.heappush(open_set, (0, self.etat_initial))
        
        came_from: Dict[str, Optional[str]] = {}
        g_score: Dict[str, float] = {self.etat_initial: 0.0}
        f_score: Dict[str, float] = {self.etat_initial: self.heuristique(self.etat_initial)}
        
        explored = set()
        
        while open_set:
            current_f, current = heapq.heappop(open_set)
            
            if current in explored:
                continue
                
            explored.add(current)
            
            if current == self.etat_final:
                chemin = []
                node = current
                while node is not None:
                    chemin.append(node)
                    node = came_from.get(node)
                chemin.reverse()
                
                info = {
                    'chemin': chemin,
                    'noeuds_explores': list(explored),
                    'g_score': g_score,
                }
                return chemin, info
            
            if current in self.graphe:
                for neighbor in self.graphe.neighbors(current):
                    if neighbor in explored:
                        continue
                    
                    tentative_g_score = g_score[current] + self.graphe[current][neighbor]['weight']
                    
                    if neighbor not in g_score or tentative_g_score < g_score[neighbor]:
                        came_from[neighbor] = current
                        g_score[neighbor] = tentative_g_score
                        f_score[neighbor] = tentative_g_score + self.heuristique(neighbor)
                        heapq.heappush(open_set, (f_score[neighbor], neighbor))
        
        return [], {}
    
    def construire_route_complete(self, chemin: List[str]) -> List[Tuple[float, float]]:
        """
        Construit la route complète en récupérant les routes réelles entre chaque segment.
        """
        route_complete = []
        
        print("\n🗺️  Récupération des routes réelles de la carte...")
        
        for i in range(len(chemin) - 1):
            point1 = self.coordonnees[chemin[i]]
            point2 = self.coordonnees[chemin[i + 1]]
            
            print(f"   Segment {i+1}/{len(chemin)-1}: {chemin[i]} → {chemin[i+1]}")
            segment_route = self.obtenir_route_reelle(point1, point2)
            
            # Ajouter le segment (éviter les doublons au point de jonction)
            if route_complete:
                route_complete.extend(segment_route[1:])  # Skip le premier point
            else:
                route_complete.extend(segment_route)
        
        print(f"   ✓ Route complète construite avec {len(route_complete)} points")
        return route_complete
    
    def creer_simulation_animee(self, chemin: List[str], route_complete: List[Tuple[float, float]]):
        """
        Crée une carte avec simulation animée de l'agent suivant la route.
        """
        if not chemin or not route_complete:
            print("Erreur: chemin ou route vide")
            return None
        
        # Centrer la carte
        centre_lat = sum(coord[0] for coord in self.coordonnees.values()) / len(self.coordonnees)
        centre_lon = sum(coord[1] for coord in self.coordonnees.values()) / len(self.coordonnees)
        
        carte = folium.Map(
            location=[centre_lat, centre_lon],
            zoom_start=13,
            tiles='OpenStreetMap'
        )
        
        # Ajouter les marqueurs des arrêts
        for sommet in self.graphe.nodes():
            coords = self.coordonnees[sommet]
            
            if sommet == self.etat_initial:
                couleur = 'green'
                icone = 'play'
            elif sommet == self.etat_final:
                couleur = 'red'
                icone = 'stop'
            else:
                couleur = 'blue'
                icone = 'info-sign'
            
            folium.Marker(
                location=coords,
                popup=f"<b>{sommet}</b>",
                tooltip=sommet,
                icon=folium.Icon(color=couleur, icon=icone)
            ).add_to(carte)
        
        # Tracer la route complète
        folium.PolyLine(
            locations=route_complete,
            color='blue',
            weight=5,
            opacity=0.7,
            popup="Route optimale"
        ).add_to(carte)
        
        # Créer le marqueur de l'agent avec Folium - version simple et visible
        # Utiliser une icône simple qui sera facilement accessible
        agent_icon = folium.DivIcon(
            html='<div style="font-size: 30px; text-align: center;">🚗</div>',
            icon_size=(40, 40),
            icon_anchor=(20, 20)
        )
        
        # Créer le marqueur et l'ajouter à la carte
        agent_marker = folium.Marker(
            location=route_complete[0],
            icon=agent_icon,
            popup="Agent Intelligent",
            tooltip="🚗 Agent",
            name='agent_marker'  # Nom unique pour le retrouver
        )
        agent_marker.add_to(carte)
        
        # Convertir la route en JSON pour JavaScript
        route_json = json.dumps([[coord[0], coord[1]] for coord in route_complete])
        chemin_json = json.dumps(chemin)
        
        # Ajouter le script JavaScript pour l'animation
        simulation_script = f"""
        <script>
        // Données de la route
        const route = {route_json};
        const chemin = {chemin_json};
        let currentIndex = 0;
        let isPlaying = false;
        let animationSpeed = 50; // ms entre chaque point
        let animationTimer = null;
        
        // Exposer les fonctions dans la portée globale
        window.findAgentMarker = function() {{
            // Si déjà trouvé, le retourner
            if (window.agentMarker) {{
                return window.agentMarker;
            }}
            
            if (!window._map) {{
                console.log('⚠️ Carte non trouvée');
                return null;
            }}
            
            // Chercher TOUS les marqueurs et trouver celui avec l'emoji voiture
            let foundMarker = null;
            window._map.eachLayer(function(layer) {{
                if (layer instanceof L.Marker && !foundMarker) {{
                    // Vérifier l'icône
                    if (layer._icon) {{
                        const iconHtml = layer._icon.innerHTML || '';
                        // Chercher l'emoji voiture dans le HTML
                        if (iconHtml.includes('🚗')) {{
                            foundMarker = layer;
                            window.agentMarker = layer;
                            console.log('✅ Marqueur trouvé (créé par Folium)');
                            return false; // Arrêter la recherche
                        }}
                    }}
                }}
            }});
            
            // Si pas trouvé, créer un nouveau marqueur en JavaScript
            if (!foundMarker) {{
                console.log('⚠️ Marqueur Folium non trouvé, création d\'un nouveau marqueur...');
                const agentIcon = L.divIcon({{
                    html: '<div style="font-size: 30px; text-align: center; background: white; border-radius: 50%; width: 40px; height: 40px; border: 3px solid #007bff; box-shadow: 0 2px 5px rgba(0,0,0,0.3); line-height: 40px;">🚗</div>',
                    iconSize: [40, 40],
                    iconAnchor: [20, 20]
                }});
                
                const startPoint = route[0];
                foundMarker = L.marker([startPoint[0], startPoint[1]], {{
                    icon: agentIcon,
                    zIndexOffset: 1000
                }}).addTo(window._map);
                
                window.agentMarker = foundMarker;
                console.log('✅ Nouveau marqueur créé en JavaScript');
            }}
            
            return window.agentMarker;
        }};
        
        // Fonction pour déplacer l'agent
        window.moveAgent = function() {{
            if (!isPlaying || currentIndex >= route.length) {{
                isPlaying = false;
                document.getElementById('status').innerHTML = '<strong>✅ Simulation terminée</strong>';
                document.getElementById('playBtn').style.display = 'inline-block';
                document.getElementById('pauseBtn').style.display = 'none';
                return;
            }}
            
            const [lat, lon] = route[currentIndex];
            const marker = window.findAgentMarker();
            
            if (marker) {{
                marker.setLatLng([lat, lon]);
                
                // Mettre à jour le statut
                const progress = Math.round((currentIndex / route.length) * 100);
                const currentSegment = window.getCurrentSegment(currentIndex);
                document.getElementById('status').innerHTML = 
                    `<strong>🚗 Agent en mouvement...</strong><br>` +
                    `Progression: ${{progress}}%<br>` +
                    `📍 ${{currentSegment}}`;
                
                // Centrer la carte sur l'agent (optionnel)
                if (window._map) {{
                    window._map.setView([lat, lon], window._map.getZoom(), {{animate: false}});
                }}
            }}
            
            currentIndex++;
            animationTimer = setTimeout(window.moveAgent, animationSpeed);
        }};
        
        window.getCurrentSegment = function(index) {{
            const segmentLength = route.length / (chemin.length - 1);
            const segmentIndex = Math.min(Math.floor(index / segmentLength), chemin.length - 2);
            if (segmentIndex >= 0 && segmentIndex < chemin.length - 1) {{
                return `${{chemin[segmentIndex]}} → ${{chemin[segmentIndex + 1]}}`;
            }}
            return chemin[chemin.length - 1];
        }};
        
        // Contrôles
        window.startSimulation = function() {{
            // Toujours essayer de trouver le marqueur avant de démarrer
            const marker = window.findAgentMarker();
            
            if (!marker) {{
                console.error('❌ Marqueur non trouvé');
                alert('⚠️ Marqueur de l\'agent non trouvé.\\n\\nVeuillez :\\n1. Attendre 3-4 secondes après le chargement\\n2. Actualiser la page\\n3. Vérifier la console (F12)');
                return;
            }}
            
            console.log('▶️ Démarrage de la simulation...');
            
            if (currentIndex >= route.length) {{
                currentIndex = 0; // Réinitialiser
            }}
            
            // Repositionner le marqueur au départ
            if (route.length > 0) {{
                const [lat, lon] = route[0];
                marker.setLatLng([lat, lon]);
                currentIndex = 0;
                if (window._map) {{
                    window._map.setView([lat, lon], window._map.getZoom());
                }}
            }}
            
            isPlaying = true;
            document.getElementById('playBtn').style.display = 'none';
            document.getElementById('pauseBtn').style.display = 'inline-block';
            document.getElementById('status').innerHTML = '<strong style="color: blue;">▶️ Simulation en cours...</strong>';
            
            // Démarrer l'animation
            window.moveAgent();
        }};
        
        window.pauseSimulation = function() {{
            isPlaying = false;
            if (animationTimer) {{
                clearTimeout(animationTimer);
            }}
            document.getElementById('playBtn').style.display = 'inline-block';
            document.getElementById('pauseBtn').style.display = 'none';
            document.getElementById('status').innerHTML = '<strong>⏸️ Simulation en pause</strong>';
        }};
        
        window.resetSimulation = function() {{
            isPlaying = false;
            if (animationTimer) {{
                clearTimeout(animationTimer);
            }}
            currentIndex = 0;
            const marker = window.findAgentMarker();
            if (marker && route.length > 0) {{
                const [lat, lon] = route[0];
                marker.setLatLng([lat, lon]);
                if (window._map) {{
                    window._map.setView([lat, lon], window._map.getZoom());
                }}
            }}
            document.getElementById('playBtn').style.display = 'inline-block';
            document.getElementById('pauseBtn').style.display = 'none';
            document.getElementById('status').innerHTML = '<strong>Prêt à démarrer</strong>';
        }};
        
        window.changeSpeed = function(speed) {{
            animationSpeed = speed;
            const speedText = speed === 20 ? 'Rapide' : speed === 50 ? 'Normale' : 'Lente';
            document.getElementById('speedDisplay').textContent = `Vitesse: ${{speedText}}`;
        }};
        
        // Initialiser après le chargement de la carte
        window.addEventListener('load', function() {{
            // Attendre que la carte Leaflet soit complètement chargée
            setTimeout(function() {{
                const marker = window.findAgentMarker();
                
                if (marker) {{
                    console.log('✅ Marqueur de l\'agent initialisé avec succès !');
                    document.getElementById('status').innerHTML = '<strong style="color: green;">✅ Prêt - Cliquez sur Démarrer</strong>';
                }} else {{
                    console.error('❌ Impossible de trouver ou créer le marqueur');
                    document.getElementById('status').innerHTML = '<strong style="color: red;">❌ Erreur - Actualisez la page</strong>';
                }}
            }}, 2000);
        }});
        </script>
        """
        
        # Panneau de contrôle
        controls_html = f'''
        <div style="position: fixed; 
                    top: 10px; right: 10px; width: 300px; 
                    background-color: white; border:2px solid #007bff; z-index:9999; 
                    font-size:14px; padding: 15px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.2);">
        <h3 style="margin-top: 0; color: #007bff;">🤖 Simulation Agent Intelligent</h3>
        
        <div id="status" style="margin: 10px 0; padding: 8px; background: #f0f0f0; border-radius: 4px;">
            Prêt à démarrer
        </div>
        
        <div style="margin: 10px 0;">
            <button id="playBtn" onclick="startSimulation()" 
                    style="padding: 8px 15px; margin: 5px; background: #28a745; color: white; border: none; border-radius: 4px; cursor: pointer;">
                ▶️ Démarrer
            </button>
            <button id="pauseBtn" onclick="pauseSimulation()" 
                    style="display: none; padding: 8px 15px; margin: 5px; background: #ffc107; color: black; border: none; border-radius: 4px; cursor: pointer;">
                ⏸️ Pause
            </button>
            <button onclick="resetSimulation()" 
                    style="padding: 8px 15px; margin: 5px; background: #dc3545; color: white; border: none; border-radius: 4px; cursor: pointer;">
                🔄 Réinitialiser
            </button>
        </div>
        
        <div style="margin: 10px 0;">
            <label>Vitesse:</label><br>
            <button onclick="changeSpeed(20)" style="padding: 5px 10px; margin: 2px; font-size: 12px;">Rapide</button>
            <button onclick="changeSpeed(50)" style="padding: 5px 10px; margin: 2px; font-size: 12px;">Normale</button>
            <button onclick="changeSpeed(100)" style="padding: 5px 10px; margin: 2px; font-size: 12px;">Lente</button>
            <div id="speedDisplay" style="margin-top: 5px; color: #666;">Vitesse: Normale</div>
        </div>
        
        <hr style="margin: 10px 0;">
        <div style="font-size: 12px; color: #666;">
            <strong>Chemin optimal:</strong><br>
            {' → '.join(chemin)}
        </div>
        </div>
        '''
        
        # Ajouter les scripts et contrôles
        carte.get_root().html.add_child(folium.Element(simulation_script))
        carte.get_root().html.add_child(folium.Element(controls_html))
        
        # Script pour exposer la carte et le marqueur Leaflet
        init_script = '''
        <script>
        // Exposer la carte Leaflet globalement
        window.addEventListener('load', function() {
            setTimeout(function() {
                // Trouver toutes les cartes Leaflet
                const mapDivs = document.querySelectorAll('.folium-map');
                if (mapDivs.length > 0) {
                    const mapDiv = mapDivs[0];
                    if (mapDiv._leaflet_id) {
                        // Récupérer l'instance de la carte depuis Leaflet
                        window._map = L.map._instances[mapDiv._leaflet_id];
                        if (!window._map) {
                            // Alternative: chercher dans tous les objets Leaflet
                            for (let id in L.map._instances) {
                                window._map = L.map._instances[id];
                                break;
                            }
                        }
                    }
                }
                
                // Trouver le marqueur de l'agent en cherchant dans toutes les couches
                if (window._map) {
                    window._map.eachLayer(function(layer) {
                        if (layer instanceof L.Marker) {
                            const iconElement = layer._icon;
                            if (iconElement) {
                                const html = iconElement.innerHTML || '';
                                if (html.includes('agent-vehicle') || html.includes('🚗')) {
                                    window.agentMarker = layer;
                                    console.log('✅ Marqueur de l\'agent trouvé');
                                }
                            }
                        }
                    });
                }
            }, 2000);
        });
        </script>
        '''
        carte.get_root().html.add_child(folium.Element(init_script))
        
        return carte


def main():
    print("="*60)
    print("🤖 SIMULATION ANIMÉE D'AGENT INTELLIGENT")
    print("L'agent suit les vraies routes de la carte")
    print("="*60)
    
    agent = SimulationAgent(
        etat_initial="Rond-point Victoire",
        etat_final="Gare Centrale"
    )
    
    print("\n🔨 Construction du graphe...")
    agent.construire_graphe_complet()
    print(f"   ✓ {agent.graphe.number_of_nodes()} sommets")
    print(f"   ✓ {agent.graphe.number_of_edges()} arcs")
    
    print("\n🔍 Recherche du chemin optimal (A*)...")
    chemin, info = agent.algorithme_astar()
    
    if not chemin:
        print("❌ Aucun chemin trouvé")
        return
    
    print(f"   ✓ Chemin trouvé: {' → '.join(chemin)}")
    
    # Construire la route complète avec les vraies routes
    route_complete = agent.construire_route_complete(chemin)
    
    print("\n🎬 Création de la simulation animée...")
    carte = agent.creer_simulation_animee(chemin, route_complete)
    
    if carte:
        nom_fichier = "simulation_agent_animee.html"
        carte.save(nom_fichier)
        print(f"\n✅ Simulation sauvegardée dans: {nom_fichier}")
        print("\n📋 Instructions:")
        print("   1. Ouvrez le fichier dans votre navigateur")
        print("   2. Cliquez sur 'Démarrer' pour lancer la simulation")
        print("   3. L'agent (🚗) suivra la route réelle de la carte")
        print("   4. Utilisez les contrôles pour gérer la simulation")


if __name__ == "__main__":
    main()

