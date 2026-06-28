# Data-Driven Fluid Flow Analysis using Dynamic Mode Decomposition

This project applies Dynamic Mode Decomposition (DMD) to time-resolved fluid-flow data to identify dominant spatiotemporal patterns, oscillation frequencies, and reduced-order dynamics.

The main goal is to take a sequence of flow-field snapshots and extract the important structures that describe how the flow evolves over time.

---

## Problem Solved

Fluid flow around objects such as cylinders can look complicated because vortices form, move, and shed periodically. Manually inspecting every flow snapshot is difficult, especially when the dataset contains many spatial points and many time steps.

Dynamic Mode Decomposition helps solve this problem by decomposing the flow into:

* **Spatial modes** — the dominant flow patterns
* **Frequencies** — how fast each pattern oscillates
* **Growth or decay rates** — whether each pattern is stable, growing, or dying out
* **Reduced-order dynamics** — a compact representation of the original high-dimensional flow

Instead of analyzing the full flow field directly, this project builds a lower-dimensional model that captures the main behavior of the system.

---

## Technical Overview

The input to the project is a sequence of flow-field snapshots. Each snapshot represents the state of the flow at one time instant.

For fluid-flow data, each snapshot can be a vorticity field. Vorticity describes local rotation in the fluid.

In simple words:

```text
Velocity tells where the fluid is moving.
Vorticity tells where the fluid is swirling.
```

For cylinder-wake flow, vorticity is useful because the wake is dominated by alternating vortices shed from the cylinder.

---

## Snapshot Matrix Construction

Each flow snapshot is flattened into a column vector. The full dataset is arranged as a snapshot matrix:

$$
X = [x_1, x_2, x_3, \dots, x_m]
$$

where:

* (x_1, x_2, x_3, \dots) are flow snapshots
* Each column is the full flow field at one time instant
* Rows represent spatial locations
* Columns represent time snapshots

DMD assumes that the next flow snapshot can be approximately predicted from the current snapshot.

So the data is split into two shifted matrices:

$$
X_1 = [x_1, x_2, x_3, \dots, x_{m-1}]
$$

$$
X_2 = [x_2, x_3, x_4, \dots, x_m]
$$

DMD tries to find a linear operator (A) such that:

$$
X_2 \approx AX_1
$$

In simple words:

> What linear rule takes the current flow field to the next flow field?

---

## Why SVD Is Used

The full flow field can contain thousands of spatial values per snapshot. Directly computing the full operator (A) is expensive and unnecessary.

To reduce the size of the problem, Singular Value Decomposition is applied:

$$
X_1 = U \Sigma V^T
$$

where:

| Term     | Meaning                              |
| -------- | ------------------------------------ |
| (U)      | Dominant spatial patterns            |
| (\Sigma) | Importance or energy of each pattern |
| (V^T)    | Time variation of those patterns     |

Instead of keeping every possible pattern, only the most important modes are retained.

In this project, a rank-21 reduced model was used:

```text
DMD rank: 21
Time step: 0.2
Cumulative SVD energy at rank 21: 0.999999
Relative reconstruction error: 0.000772
```

This means the reduced model captured almost all of the important flow information while using far fewer dimensions than the original dataset.

---

## Reduced-Order DMD Operator

The full flow evolution operator (A) is very large. DMD therefore computes a smaller reduced-order operator:

$$
\tilde{A} = U_r^T X_2 V_r \Sigma_r^{-1}
$$

where (r) is the chosen DMD rank.

In this project:

$$
r = 21
$$

The reduced operator (\tilde{A}) describes how the flow evolves in a compressed 21-dimensional space instead of the original high-dimensional space.

This is why DMD is useful for reduced-order modeling.

---

## DMD Eigenvalues and Modes

After computing the reduced DMD operator, the project extracts eigenvalues and modes.

Each DMD eigenvalue describes the time behavior of a mode.

| Eigenvalue Location | Meaning             |
| ------------------- | ------------------- |
| Inside unit circle  | Mode decays         |
| Outside unit circle | Mode grows          |
| On unit circle      | Mode remains stable |
| Complex eigenvalue  | Mode oscillates     |

For periodic vortex shedding, many eigenvalues are expected to lie close to the unit circle. This indicates stable oscillatory behavior.

Each DMD mode represents a spatial flow pattern associated with a frequency.

A simple way to understand this is:

> Each DMD mode is a hidden flow pattern. DMD tells what the pattern looks like and how it evolves in time.

---

## Project Structure

```mermaid
flowchart TD
    A["Time-Resolved Flow Data<br/>Vorticity Snapshots"] --> B["Data Loading<br/>and Preprocessing"]

    B --> C["Snapshot Matrix<br/>X"]
    C --> D["Shifted Snapshot Matrices<br/>X₁ and X₂"]

    D --> E["Singular Value Decomposition<br/>X₁ = UΣVᵀ"]

    E --> F["Rank Selection<br/>r = 21"]
    F --> G["Reduced-Order DMD Operator<br/>Ã"]

    G --> H["Eigenvalue Analysis"]
    G --> I["DMD Mode Extraction"]

    H --> J["Frequencies and<br/>Growth/Decay Rates"]
    I --> K["Dominant Spatial<br/>Flow Patterns"]

    J --> L["Flow Reconstruction"]
    K --> L

    L --> M["Original vs Reconstructed<br/>Snapshot Comparison"]
    M --> N["Error Analysis"]

    H --> O["DMD Eigenvalue Plot"]
    I --> P["DMD Mode Plots"]
    L --> Q["Reconstruction Plots"]

    N --> R["outputs/<br/>Plots, CSVs,<br/>Summary Results"]
    O --> R
    P --> R
    Q --> R

    classDef data fill:#1f2937,stroke:#9ca3af,color:#ffffff;
    classDef process fill:#111827,stroke:#9ca3af,color:#ffffff;
    classDef output fill:#0f172a,stroke:#9ca3af,color:#ffffff;

    class A,B,C,D data;
    class E,F,G,H,I,J,K,L,M,N process;
    class O,P,Q,R output;
```

---

## Repository Layout

```mermaid
flowchart LR
    A["fluid-flow-dmd-analysis"] --> B["data/"]
    A --> C["src/"]
    A --> D["outputs/"]
    A --> E["requirements.txt"]
    A --> F["README.md"]

    B --> B1["Flow-field data<br/>or snapshot files"]

    C --> C1["Data loading"]
    C --> C2["Snapshot matrix creation"]
    C --> C3["DMD computation"]
    C --> C4["Plotting and analysis"]

    D --> D1["DMD eigenvalues"]
    D --> D2["DMD modes"]
    D --> D3["Reconstruction comparison"]
    D --> D4["Error plots"]
    D --> D5["Frequency table"]

    classDef root fill:#1f2937,stroke:#9ca3af,color:#ffffff;
    classDef folder fill:#111827,stroke:#9ca3af,color:#ffffff;
    classDef file fill:#0f172a,stroke:#9ca3af,color:#ffffff;

    class A root;
    class B,C,D folder;
    class E,F file;
    class B1,C1,C2,C3,C4,D1,D2,D3,D4,D5 folder;
```

---

## Folder Layout

```text
fluid-flow-dmd-analysis/
│
├── data/
│   └── flow-field snapshot data
│
├── src/
│   ├── dmd_main.py
│   ├── dmd_utils.py
│   └── plotting_utils.py
│
├── outputs/
│   ├── 05_dmd_eigenvalues.png
│   ├── 06_dmd_modes.png
│   ├── 07_reconstruction_comparison.png
│   └── 09_frequency_table.csv
│
├── requirements.txt
├── dmd_project.ipynb
└── README.md
```

---

## Setup

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment.

For Windows:

```bash
.venv\Scripts\activate
```

For Mac or Linux:

```bash
source .venv/bin/activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## Usage

Run the notebook:

```bash
jupyter notebook dmd_project.ipynb
```

Or run the Python script:

```bash
python src/dmd_main.py
```

After running the project, plots and result files are saved in the `outputs/` folder.

---

## Outputs

| Output                    | Description                                                  |
| ------------------------- | ------------------------------------------------------------ |
| Original snapshot         | Shows the actual flow or vorticity field at a selected time  |
| Reconstructed snapshot    | Shows the DMD-reconstructed flow field                       |
| Error snapshot            | Shows the difference between original and reconstructed data |
| DMD eigenvalue plot       | Shows modal stability and oscillatory behavior               |
| DMD modes                 | Shows dominant spatial flow patterns                         |
| Frequency table           | Lists the dominant frequencies extracted from DMD            |
| Reconstruction comparison | Compares original and reconstructed flow evolution           |

---

## How to Interpret the Results

### Original Vorticity Snapshot

This shows the actual flow field. For cylinder-wake data, alternating positive and negative vorticity regions represent vortices shedding from opposite sides of the cylinder.

### DMD Eigenvalue Plot

The eigenvalue plot shows how each DMD mode behaves over time.

Eigenvalues close to the unit circle indicate stable oscillatory behavior, which is expected for periodic vortex shedding.

### DMD Modes

DMD modes show the dominant spatial patterns in the flow.

For cylinder wake, some modes may represent the mean wake, while others represent oscillatory vortex-shedding structures and their harmonics.

### Reconstruction Comparison

The reconstruction comparison shows how well the reduced-order DMD model reproduces the original flow data.

In this project, the relative reconstruction error was:

```text
0.000772
```

This indicates that the rank-21 DMD model reconstructed the original flow field with very high accuracy.

---

## Difference Between DMD and SINDy

| Method | What It Finds                            |
| ------ | ---------------------------------------- |
| DMD    | Modes, frequencies, and dynamic patterns |
| SINDy  | Explicit governing equations             |

DMD is useful when the goal is to identify coherent structures and their time behavior.

SINDy is useful when the goal is to discover interpretable differential equations from data.

---

## Technical Stack

* Python
* NumPy
* SciPy
* Matplotlib
* Jupyter Notebook
* Dynamic Mode Decomposition
* Singular Value Decomposition
* Reduced-order modeling
* Fluid-flow analysis

---

## Learning Objective

This project demonstrates how DMD can be used to analyze high-dimensional fluid-flow data and extract a compact representation of the dominant dynamics.

The project focuses on:

* Building snapshot matrices from flow data
* Applying SVD for dimensionality reduction
* Constructing a reduced-order DMD model
* Extracting DMD eigenvalues, modes, and frequencies
* Reconstructing the original flow field
* Evaluating reconstruction accuracy

---

## Interview Explanation

I applied Dynamic Mode Decomposition to time-resolved fluid-flow data to extract dominant spatiotemporal patterns and frequencies. I built shifted snapshot matrices, used SVD to reduce the high-dimensional flow field, and constructed a rank-21 DMD model. The model captured 99.9999% cumulative SVD energy and achieved a relative reconstruction error of 0.000772, showing that the dominant flow dynamics were represented accurately in a compact reduced-order form.

---

## Summary

This project uses Dynamic Mode Decomposition to convert high-dimensional flow snapshots into interpretable spatial modes, frequencies, and reduced-order dynamics.

It shows how DMD can be used as a data-driven tool for understanding periodic fluid-flow behavior, especially vortex-dominated flows such as cylinder wake.
