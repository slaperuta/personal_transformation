# Transformation Project

## Planar Directed Hamiltonian Cycle → Planar Bipartite Hamiltonian Cycle (Max Degree 3)

### Quick Guide

Install dependencies from `requirements.txt`

Run with `python transformation.py <input_path> <optional: output_root>`

Input file should be a .csv consisting of directed edges.

Row `u,v` is interpreted as directed edge from node u to node v.

Outputs .csv containing edges in same format as input files of transformed problem, along with procedurally generated graph in a .png file. The representation generated in the .png may have overlapping edges, but the graph itself is still planar.