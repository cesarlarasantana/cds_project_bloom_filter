#!/bin/bash -l
#SBATCH --ntasks=1
#SBATCH --time=00:30:00

loadminiforge
conda activate mycondaenv2
python example_print_sum.py
conda deactivate