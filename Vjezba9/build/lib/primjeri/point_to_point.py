"""Poruka putuje u krug: 0 -> 1 -> 2 -> ... -> N-1 -> 0.

Prijevod: PP_20-21/Vj09/Point-to-Point (C#, MPI.NET) -> Python, mpi4py.
Pokretanje: uv run mpiexec -n 4 python -u primjeri/point_to_point.py   (potrebna su barem 2 procesa)
"""
from mpi4py import MPI

comm = MPI.COMM_WORLD

if comm.rank == 0:
    # Program za rank 0.
    # Treći parametar (tag) primatelj koristi da razlikuje vrste poruka.
    comm.send("Hello!", dest=1, tag=0)

    msg = comm.recv(source=MPI.ANY_SOURCE, tag=0)

    print(f'Rank {comm.rank} received message "{msg}".')
else:
    # Program za sve ostale rankove
    msg = comm.recv(source=comm.rank - 1, tag=0)

    print(f'Rank {comm.rank} received message: "{msg}".')

    comm.send(f"{msg}, {comm.rank}", dest=(comm.rank + 1) % comm.size, tag=0)
