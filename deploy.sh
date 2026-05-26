
#bin/bash

echo "Iniciando el despliegue automatico de don alberto"

cd /home/$USER/moto-api

echo "Trayendo la ultima version desde git"

git pull origin master

echo "Asegurando las dependencias"
source venv/bin/activate
pip install -r requeriments.txt --quiet

echo "Reiniciando el motor gunicorn"
sudo systemctl restart gigamoto.sevice

echo "Despliegue completado el estado actual es:"
sudo systemctl status gigamoto.service | grep "Active:"


