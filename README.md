# Darts Distribution Analyzer

A Python GUI application that analyzes dart throw patterns and calculates optimal aiming strategies using statistical methods.

## Features

- **Interactive Dartboard**: Click-to-throw simulation with realistic dartboard physics
- **Statistical Analysis**: Calculates confidence ellipses for throw distribution patterns
- **Optimization**: Uses simulated annealing to find optimal aim points for maximum expected score
- **Real Dartboard Physics**: Proper scoring zones including bullseye, doubles, triples, and misses

## How it Works

1. Click on the dartboard to simulate dart throws
2. Click "Calculate" to analyze your throw pattern and generate a confidence ellipse
3. The app automatically calculates the optimal aiming point (shown as a black dot) to maximize your expected score based on your throwing pattern

## Requirements

- Python 3.x
- tkinter (usually comes with Python)
- numpy
- scipy

## Usage

Run the main GUI:
```bash
python gui.py
```

Or run the basic version:
```bash
python main.py
```

## Files

- `gui.py`: Main GUI application with interactive dartboard
- `stats.py`: Statistical analysis classes for calculating throw distributions
- `main.py`: Basic/alternative entry point
- `dartboard.png`: Dartboard image asset

## Math Behind It

The app uses multivariate normal distributions to model your throwing pattern, then performs Monte Carlo simulation with simulated annealing optimization to find the aim point that maximizes expected score given your personal throwing accuracy.
