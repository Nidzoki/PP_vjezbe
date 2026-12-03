"""Proces-dijete za roditelj.py (prijevod PP_20-21/Vj11/PingPong/Child).

Ne pokreće se izravno; pokreće ga roditelj.py.
"""
from mpi4py import MPI

parent = MPI.Comm.Get_parent()
print("TEST")

# COMM_WORLD djece sadrži samo djecu (4 procesa), ne i roditelja.
print(MPI.COMM_WORLD.size)

parent.Disconnect()
