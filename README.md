# OmniSafe PPO Training

Dieses Projekt trainiert und visualisiert einen PPO-Agenten mit OmniSafe für die
Safety-Gymnasium-Umgebung `SafetyCarGoal1-v0`.

## Dateien

- `main.py`: Konfiguration und Training des PPO-Agenten.
- `plot_training.py`: Erstellt Diagramme aus einer `progress.csv`.
- `visual.py`: Rendert Videos für gespeicherte Checkpoints.
- `runs/`: Gespeicherte Trainingsläufe, Metriken und Modelle.

## Voraussetzungen

Eine Python-Umgebung mit `omnisafe`, `pandas` und `matplotlib` wird benötigt.

## Verwendung

```powershell
python main.py
python plot_training.py
python visual.py
```

Die Skripte verwenden lokal gespeicherte Trainingsdaten. Die Pfade in
`plot_training.py` und `visual.py` können bei Bedarf an den gewünschten Lauf
angepasst werden.
