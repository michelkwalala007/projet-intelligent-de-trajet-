@echo off
echo ========================================
echo Installation des dependances Python
echo ========================================
echo.

python -m pip install --upgrade pip
python -m pip install folium networkx requests geopy osmnx

echo.
echo ========================================
echo Installation terminee !
echo ========================================
echo.
echo Vous pouvez maintenant executer :
echo   python trajet_kinshasa.py
echo.
pause

