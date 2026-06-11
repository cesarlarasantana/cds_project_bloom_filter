#!/bin/bash -l
#SBATCH --cluster=wice
#SBATCH --account=lp_h_ds_students
#SBATCH --time=00:05:00
conda activate mycondaenv2
python execute_T2_Q2_plot.py
conda deactivate