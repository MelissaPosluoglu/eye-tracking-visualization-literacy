# Eye-Tracking & Visualization Literacy

> Investigating how visual attention and gaze behavior relate to
> visualization comprehension using eye-tracking data.

![Python](https://img.shields.io/badge/Python-3.11-31756B)
![Research](https://img.shields.io/badge/Focus-Human--Computer%20Interaction-31756B)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

## Overview

A collaborative research project investigating the relationship between
visualization literacy, visual search behavior, cognitive workload,
and task performance.

The study combines Tobii eye-tracking recordings with the Mini-VLAT
assessment and Python-based data analysis to explore how participants
process different forms of data visualization.

## Research Questions

- How does visual search behavior relate to visualization literacy?
- Do participants with different performance scores allocate visual
  attention differently?
- How are fixation patterns and AOI transitions associated with
  task performance?
- How do participants perceive cognitive workload and time pressure?

## Selected Research Visualizations

### Visualization Comprehension

![Visualization comprehension](docs/images/response_accuracy.png)

Correct response rates across different visualization types in Test A.

### Self-Reported Workload

![Cognitive workload](docs/images/cognitive_workload.png)

Distribution of valid participant ratings across workload-related
feedback dimensions in Test A.

## Analysis Workflow

```mermaid
flowchart TD
    A[Tobii Eye-Tracking Recordings] --> B[Data Preprocessing]
    B --> C[Task Segmentation]
    C --> D[Fixation and Saccade Analysis]
    D --> E[AOI Metric Extraction]
    E --> F[Statistical Analysis]
    F --> G[Scientific Visualizations and Reports]
```

## Core Analysis Methods

| Method | Purpose |
|---|---|
| Fixation analysis | Examine visual attention and fixation duration |
| Saccade analysis | Analyze gaze movements between locations |
| AOI analysis | Evaluate attention across defined areas of interest |
| Scanpath analysis | Explore the temporal sequence of gaze movements |
| Heatmap visualization | Represent spatial fixation density |
| Correlation analysis | Investigate associations with task performance |
| Regression analysis | Explore relationships between gaze metrics |
| Workload analysis | Evaluate self-reported task difficulty and workload |

## Exploratory Results

Selected results reproduced from the existing Test A correlation scripts:

| Metric | Spearman rho | p-value |
|---|---:|---:|
| Time to first fixation | -0.110 | 0.24112 |
| AOI transitions | -0.221 | 0.01753 |
| Irrelevant fixation ratio | -0.169 | 0.07044 |

These results are exploratory. Multiple measurements from the same
participants may affect the interpretation of conventional correlation
significance tests. The associations do not establish causality.

See the [research methodology](docs/methodology.md) for further details.

## Technology Stack

| Technology | Application |
|---|---|
| Python | Research software and data processing |
| Pandas | Tabular data manipulation |
| NumPy | Numerical computations |
| SciPy | Statistical analysis |
| Matplotlib | Scientific visualization |
| Seaborn | Statistical plotting |
| Pingouin | Statistical analysis |
| Pillow | Stimulus-based image processing |
| ReportLab | PDF report generation |
| Tobii | Eye-tracking data acquisition |

## Repository Structure

```text
eye-tracking-visualization-literacy/
├── data/                 # Research data and stimulus files
├── docs/
│   ├── images/           # Selected research visualizations
│   └── methodology.md    # Research methodology and limitations
├── results/              # Analysis outputs and reports
├── scripts/
│   ├── testA/            # Test A analysis
│   ├── testB/            # Test B analysis
│   ├── testC/            # Test C analysis
│   ├── testD/            # Test D analysis
│   └── export_portfolio_figures.py
├── All_Participants_Visualizations.pdf
├── requirements.txt
├── LICENSE
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.11
- Git

### Installation

Clone the repository:

```bash
git clone https://github.com/MelissaPosluoglu/eye-tracking-visualization-literacy.git
cd eye-tracking-visualization-literacy
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Or on macOS and Linux:

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Reproducing the Analysis

Run the following commands from the repository root.

### Statistical Analysis

```bash
python scripts/testA/correlation_ttff.py
python scripts/testA/correlation_transitions.py
python scripts/testA/correlation_irrelevant_ratio.py
```

### Generate Research Figures

```bash
python scripts/export_portfolio_figures.py
```

The generated figures are saved in `docs/images/`.

Additional fixation, saccade, scanpath, and AOI analysis scripts are
available in the individual test directories. Some require
participant-specific configuration and have their own input
and output paths.

## Verification

The following checks have been completed using Python 3.11
on Windows:

- Dependency installation and consistency check
- Core library import verification
- Python syntax compilation
- Execution of three Test A correlation scripts
- Generation of selected research visualizations

These checks do not constitute full validation of every analysis script.

## Research Data

Research data should only be used and redistributed where authorized
under the original study's data-sharing permissions.

## Authors

This project was developed as a collaborative research project by:

- Assiele Meragi
- Melissa Posluoglu
- Gülsen Uzunoglu
- Eliana Elshani
- Jessica Belovs

## License

See [LICENSE](LICENSE) for the software license.
