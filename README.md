# Bloom Filter Implementation and Performance Analysis
**Course:** Concepts of Data Science 
**Team Members:** Malonda Massicott and César Lara
**Lecturer:** Prof. Geert Jan BEX

## 1. Project Summary
The objective of this project is the implementation and evaluation of a space-efficient **Bloom Filter**. Utilizing a **functional programming approach**, we assess how the number of hash functions and dataset scale impact memory compression and computational speed. 

Benchmarks were executed on a **Local PC** and scaled to **$10^6$ (one million) elements** on the **VSC (Vlaams Supercomputer Centrum)** infrastructure. By utilizing the **Mindwell** and **Wice** clusters, we ensured high-performance execution and precise timing measurements for large-scale data samples.

## 2. Methodology and Implementation
### Functional Approach
In accordance with course requirements, the filter is implemented as a Python module using **immutable state management**. 
*   **State Container:** A `namedtuple` (`BloomFilterState`) encapsulates the bit array and metadata ($m$ and $k$).
*   **Pure Functions:** Logic is separated into discrete functions for initialization, insertion, and verification. This ensures the code is modular, readable, and suitable for high-performance benchmarking.

### Complexity and Efficiency
*   **Time:** The implementation achieves **$O(k)$** for both insertion and search operations. Since the hash count ($k$) is fixed, query speed remains constant regardless of whether the filter holds 100 or 1,000,000 items.
*   **Space ($O(m)$):** We utilize the `bitarray` C-extension to minimize memory. This allows us to represent **1,000,000 items** in a compact bit-level array, achieving significant compression compared to raw string storage.

## 3. HPC Environment and Deployment
For large-scale benchmarks, we utilized the **VSC infrastructure** via the **Open OnDemand** web portal. Interactive compute nodes on the **Mindwell** and **Wice** clusters were used to facilitate real-time visualization and performance evaluation within the **JupyterLab** environment. This allowed us to verify the software's performance at a scale of $10^6$ elements, ensuring that timing results were reflective of the algorithm’s efficiency rather than local hardware limitations.

## 4. Summary of Conclusions
### Test 1: Accuracy
*   The False Positive Rate (FPR) remains at the target 1% as long as the dataset remains within the designed capacity.
*   Once the sample size exceeds the intended capacity, the FPR increases exponentially. This confirms that Bloom Filters are non-resizable and require accurate initial parameters based on expected load.
*   Performance was identical for **Natural Language (Words)** and **DNA Sequences**, validating the robustness of the MurmurHash3 family for both high-entropy and low-entropy data types.

### Test 2: Time and Performance
*   Benchmarks confirmed that total execution time increases linearly with the number of items, proving each individual operation takes constant time ($O(k)$). 
*   HPC nodes processed **1,000,000 items in approximately 1.0 seconds**, proving the structure's suitability for Big Data applications and supercomputing environments.

## 5. Repository Structure
The project utilizes a branching strategy to reflect collaborative development:
*   **Branch: `core-logic`**: Contains the foundational functional module (`bloom_function.py`) and administrative files.
*   **Branch: `hpc-experiments`**: Contains benchmarking notebooks and comparative performance plots generated on the VSC cluster.

## 6. Project Execution and Usage
The implementation is designed to be used as a modular library. To execute the project on the VSC cluster, users should utilize the **Python 3.10 toolchain** and ensure a virtual environment is active containing the `mmh3`, `bitarray`, `plotly` and `pandas` dependencies.

### Interactive Mode
The primary analysis is contained within the `Tests_1+2_Demo.ipynb` notebook. This notebook can be launched via the VSC Open OnDemand portal. It allows for:
1. Logic verification.
2. Real-time generation of $10^6$ element samples.
3. Interactive visualization of performance benchmarks.

### Batch Execution
For non-interactive benchmarking, a SLURM job script (`job_script.sh`) is provided. This script automates the execution of the (`Tests_1+2_Demo.ipynb`) notebook on the **Mindwell** cluster nodes, ensuring that timing results are gathered in a dedicated, high-performance environment free from local hardware limitations. The batch generates an HTML version of the complete analysis (`Results_Test_1+2.html`), which preserves all Plotly interactive visualizations. An execution log (`test_execution.txt`) is also produced to record the system state and necessary installations.

## 7. Mathematical Formulas
The Bloom Filter's parameters $m$ (bit count) and $k$ (hash iterations) were derived from the target False Positive Rate ($p$) and the number of expected items ($n$) using the following calculations:
- $m = -\frac{n \ln p}{(\ln 2)^2}$
- $k = \frac{m}{n} \ln 2$

## 8. Academic References
The theoretical framework and mathematical formulas implemented in this project are based on the following academic and technical resources:

*   **Bhayani, Arpit.** (2023). *Bloomfilters*. [Online]. Available: https://arpitbhayani.me/blogs/bloom-filters/
*   **Bloom, Burton.** (1970). *Space/Time Trade-Offs in Hash Coding with Allowable Errors*. Computer Usage Company, Newton Upper Falls, Massachusetts. USA. [Online]. Available: https://dl.acm.org/doi/epdf/10.1145/362686.362692
*   **Cao, Pei.** (1998). *Bloom Filters - The Math*. University of Wisconsin. [Online]. Available: https://pages.cs.wisc.edu/~cao/papers/summary-cache/node8.html
*   **Genovese, Christopher and Reinhart, Alex.** (2022). *Hashing*. Lecture notes for CMU Statistics & Data Science course. [Online]. Available: https://36-750.github.io/methods/hashing/
*   **Gries, David.** (2021). *Hashing*. Class Notes of JavaHypertext and Data Structures. Cornell University. USA. [Online]. Available: https://www.cs.cornell.edu/courses/JavaAndDS/
*   **Kirsch, Adam and Mitzenmacher, Michael.** (2008). *Less Hashing, Same Performance: Building a Better Bloom Filter*. Harvard School of Engineering and Applied Sciences, Cambridge, Massachusetts. USA. [Online]. Available: https://www.eecs.harvard.edu/~michaelm/postscripts/rsa2008.pdf
*   **National Institute of Standards and Technology (NIST).** *Hash Function*. Computer Science Resource Center. [Online]. Available: https://csrc.nist.gov/glossary/term/hash_function
*   **Wyss-Galifient, Justin.** (2023). *CMSC 420: Bloom Filters*. University of Maryland. [Online]. Available: https://www.math.umd.edu/~immortal/CMSC420/notes/bloomfilters.pdf

## 9. Team Acknowledgements
This project was developed through a collaborative partnership between **Malonda Massicott** and **César Lara**. Both team members contributed to code development, the comparative performance analyses and the execution of code logic across local and supercomputing environments.
***