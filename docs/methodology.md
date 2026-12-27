\# Research Methodology



\## Research Objective



This study investigates the relationship between visualization literacy,

visual attention, and task performance using the Mini-VLAT assessment

and eye-tracking recordings.



\## Data Acquisition



Eye-tracking recordings were collected using Tobii eye trackers.

The analysis is organized into four test conditions (A–D).



The recorded data is processed using Python-based analysis scripts.



\## Analysis Workflow



1\. Eye-tracking data acquisition

2\. Task segmentation using URL events

3\. Fixation and saccade analysis

4\. Area of Interest (AOI) mapping

5\. Gaze metric extraction

6\. Statistical analysis

7\. Scientific visualization and reporting



\## Eye-Tracking Metrics



| Metric | Description |

|--------|-------------|

| TTFF | Time to first fixation on an area of interest |

| Fixation count | Number of recorded fixations |

| Dwell time | Time spent viewing an area of interest |

| AOI transitions | Number of transitions between areas of interest |

| Irrelevant fixation ratio | Relative attention allocated to task-irrelevant regions |

| Scanpath | Temporal sequence of gaze movements |



\## Statistical Methods



The project includes exploratory Spearman rank correlations,

regression analyses, and descriptive statistical visualizations.



Correlation analyses investigate associations between gaze metrics

and visualization literacy scores.



\## Reproduced Results: Test A



The following values were reproduced by executing the existing

correlation scripts with Python 3.11.



| Metric | Spearman rho | p-value |

|--------|-------------:|--------:|

| Time to first fixation | -0.110 | 0.24112 |

| AOI transitions | -0.221 | 0.01753 |

| Irrelevant fixation ratio | -0.169 | 0.07044 |



\## Limitations



The existing correlation scripts combine gaze measurements across

multiple visualization tasks and associate them with participant-level

performance scores.



Repeated measurements may violate the independence assumptions of

standard correlation significance tests.



The reported results should therefore be interpreted as exploratory

associations rather than confirmatory or causal findings.



\## Research Context



This repository originates from a collaborative research project

focused on visualization literacy and eye-tracking analysis.

