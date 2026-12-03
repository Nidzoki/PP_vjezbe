"""Vježba 9, zadatak 4: koje vrijednosti ima c u svakom procesu? (MPI.ANY_SOURCE)

Tekst zadatka: ../Vjezba9_upute.html, zadatak 4. Program je zadan; ne mijenjajte ga.
Pokretanje: uv run mpiexec -n 4 python -u zadatak4_any_source.py   (rank 0 ne radi ništa)

Pokrenite program više puta i usporedite ishode s mogućnostima koje ste
izveli na papiru.
"""
from mpi4py import MPI

comm = MPI.COMM_WORLD

a = b = c = 0

if comm.rank == 1:
    comm.send(comm.rank, dest=2, tag=0)
    a = comm.recv(source=MPI.ANY_SOURCE, tag=0)
    comm.send(a, dest=3, tag=0)
    b = comm.recv(source=MPI.ANY_SOURCE, tag=0)
    c = 2 * a + b
elif comm.rank == 2:
    a = comm.recv(source=MPI.ANY_SOURCE, tag=0)
    b = comm.recv(source=MPI.ANY_SOURCE, tag=0)
    c = 2 * a + b
    comm.send(c, dest=1, tag=0)
    comm.send(comm.rank, dest=3, tag=0)
elif comm.rank == 3:
    comm.send(comm.rank, dest=2, tag=0)
    a = comm.recv(source=MPI.ANY_SOURCE, tag=0)
    b = comm.recv(source=MPI.ANY_SOURCE, tag=0)
    comm.send(a, dest=1, tag=0)
    c = 2 * a + b

print(f"R-{comm.rank}, a={a}, b={b}, c={c}")
