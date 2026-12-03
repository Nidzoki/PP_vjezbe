"""Slanje objekta vlastite klase.

Prijevod: PP_20-21/Vj10/SerializablePP (C#, MPI.NET) -> Python, mpi4py.
Pokretanje: uv run mpiexec -n 2 python -u primjeri/serijalizacija.py

U C#-u klasa mora imati atribut [Serializable]. U mpi4py metode s malim
slovom (send, recv, bcast, scatter, gather ...) objekt automatski
serijaliziraju modulom pickle. Uvjet: klasa mora biti definirana na razini
modula, da je primatelj može pronaći (ovdje je svi procesi pokreću iz iste
datoteke).

Izvornik poruku prima u svim rankovima osim 0, a šalje je samo ranku 1: s
više od 2 procesa ostali zauvijek čekaju. Ovdje prima samo rank 1.
"""
from dataclasses import dataclass

from mpi4py import MPI


@dataclass
class Data:
    id: int
    name: str

    def __str__(self):
        return f"Id:> {self.id} Name:> {self.name}"


comm = MPI.COMM_WORLD

if comm.rank == 0:
    d = Data(1, "Test")

    comm.send(d, dest=1, tag=0)
elif comm.rank == 1:
    d = comm.recv(source=0, tag=0)

    print(d)
