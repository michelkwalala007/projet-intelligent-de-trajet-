#!/bin/bash

echo "========================================"
echo "Installation des dépendances Python"
echo "========================================"
echo ""

python3 -m pip install --upgrade pip
python3 -m pip install folium networkx requests geopy osmnx

echo ""
echo "========================================"
echo "Installation terminée !"
echo "========================================"
echo ""
echo "Vous pouvez maintenant exécuter :"
echo "  python3 trajet_kinshasa.py"
echo ""

