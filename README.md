# Day 1: Conda and Jupyter Lab setup

## Requirements
[Miniconda](https://docs.conda.io/en/latest/miniconda.html). On Windows, use Anaconda Prompt.

## How to run
```bash
conda env create -f environment.yml
conda activate ml-pipeline
python check_setup.py
jupyter lab
```
Then open `notebooks/01_setup_check.ipynb` and choose Run > Run All Cells.

## Files
- `environment.yml`: environment definition
- `check_setup.py`: confirms the packages are installed
- `notebooks/01_setup_check.ipynb`: small test pipeline
