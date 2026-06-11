#!/bin/bash -l
#SBATCH --cluster=mindwell                 
#SBATCH --partition=interactive            
#SBATCH --account=lp_mindwell_pilot        
#SBATCH --job-name=Test_Execution    
#SBATCH --nodes=1                          
#SBATCH --ntasks=1                         
#SBATCH --time=01:00:00                    
#SBATCH --mem=3395M                        
#SBATCH --output=test_execution.txt

# 1. Navigate to the working directory
cd ${SLURM_SUBMIT_DIR}

# 2. Load Python module 
module load Python/3.13.1-GCCcore-14.2.0

# 3. Initialize paths
export PATH=$HOME/.local/bin:$PATH

# 4. Install all required libraries
echo "Installing libraries..."
pip install mmh3 bitarray pandas plotly kaleido nbconvert ipykernel ipywidgets --user --quiet

# 5. Register the current environment as a kernel
python -m ipykernel install --user --name bloom_hpc --display-name "Bloom_HPC_Kernel"

# 6. Execute file

echo "Executing Test 1+2 Demo and converting to HTML..."
python -m nbconvert --to html --execute --ExecutePreprocessor.kernel_name=bloom_hpc Tests_1+2_Demo.ipynb --output Results_Test_1+2.html

echo "HPC Batch Job Finished."