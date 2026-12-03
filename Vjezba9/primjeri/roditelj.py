"""Dinamičko stvaranje procesa (Spawn): roditelj pokreće 4 procesa-djeteta.

Prijevod: PP_20-21/Vj11/PingPong/Web (C#, MPI.NET) -> Python, mpi4py.
Pokretanje: uv run mpiexec -n 1 python -u primjeri/roditelj.py

Izvornik je pokretao Child.exe s apsolutnom putanjom (C:\\Users\\...). Ovdje se
pokreće isti Python interpreter s datotekom dijete.py iz iste mape.
"""
import os
import sys

from mpi4py import MPI

maxprocs = 4
dijete = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dijete.py")

# Interkomunikator: s jedne strane roditelj(i), s druge djeca.
inter_comm = MPI.COMM_WORLD.Spawn(sys.executable, args=[dijete], maxprocs=maxprocs, root=0)

MPI.COMM_WORLD.Barrier()
inter_comm.Disconnect()
