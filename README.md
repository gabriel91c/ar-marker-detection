# AR Marker Detection

Am folosit OpenCV pentru a detecta marcaje ArUco și a proiecta o imagine peste ele, păstrând perspectiva camerei.

<p align="center">
  <img src="assets/detectarea-markerului.png" alt="Detectarea markerului în perspectivă" width="565">
</p>

## Configurare și utilizare

Generează `marker.png` cu prima comandă de mai jos. Imprimă marcajul sau afișează-l pe alt ecran. Pornește camera cu a doua comandă. Înlocuiește `shapes.png` pentru a schimba imaginea suprapusă. Q închide aplicația.

Într-un mediu virtual Python 3.12, din directorul proiectului, rulează

```sh
python -m pip install -r requirements.txt
python main.py --generate
python main.py
```

## Verificare

Generare, detecție și suprapunere pe marker sintetic verificate.
