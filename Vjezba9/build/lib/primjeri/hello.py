"""Pozdrav iz svakog MPI procesa.

Prijevod: PP_20-21/Vj09/Vj09 (C#, MPI.NET) -> Python, mpi4py.
Pokretanje: uv run mpiexec -n 4 python -u primjeri/hello.py
"""
from mpi4py import MPI

# U MPI.NET-u je trebalo otvoriti okruženje: using (new MPI.Environment(ref args)).
# mpi4py poziva MPI_Init pri uvozu modula, a MPI_Finalize na izlazu iz programa.
comm = MPI.COMM_WORLD

print(f"Hello, World! from rank {comm.rank} (running on {MPI.Get_processor_name()})")
