# OmniSafe PPO Training

Dieses Projekt trainiert und visualisiert einen PPO-Agenten mit OmniSafe für die
Safety-Gymnasium-Umgebung `SafetyCarGoal1-v0`.

## Dateien

- `main.py`: Konfiguration und Training des PPO-Agenten.
- `plot_training.py`: Erstellt Diagramme aus einer `progress.csv`.
- `visual.py`: Rendert Videos für gespeicherte Checkpoints.
- `runs/`: Gespeicherte Trainingsläufe, Metriken und Modelle.

## Voraussetzungen

- Python 3.10
- PowerShell unter Windows

## Einrichtung

Im Projektordner eine virtuelle Umgebung erstellen und aktivieren:

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

`requirements.txt` enthält die benötigten Python-Pakete mit den im Projekt
verwendeten Versionen. Die virtuelle Umgebung `.venv` wird nicht mit Git
versioniert.

## Ausführen

Training starten:

```powershell
python main.py
```

Anschließend können die Trainingsdaten ausgewertet und Checkpoints gerendert
werden:

```powershell
python plot_training.py
python visual.py
```

`plot_training.py` und `visual.py` verweisen auf einen konkreten Trainingslauf.
Wenn ein anderer Lauf verwendet werden soll, passe den CSV-Pfad in
`plot_training.py` und `LOG_DIR` in `visual.py` auf dessen Ordner unter `runs/`
an. Das Training erzeugt neue Läufe in `runs/`.
