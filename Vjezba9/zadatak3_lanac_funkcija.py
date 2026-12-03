"""Vježba 9, zadatak 3: lanac funkcija.

Tekst zadatka: ../Vjezba9_upute.html, zadatak 3.
Pokretanje: uv run mpiexec -n 4 python -u zadatak3_lanac_funkcija.py
"""
import random
import time

from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.rank
rng = random.Random(time.time_ns() * comm.size + rank)

funkcije = [
    lambda x: x,
    lambda x: x + 5,
    lambda x: x * (x + 3),
]

VALUE_TAG = 0
RESULTS_TAG = 1

if rank == 0:
    pocetni_broj = rng.randint(1, 100)
    comm.send(pocetni_broj, dest=1, tag=VALUE_TAG)

    rezultati = comm.recv(source=1, tag=RESULTS_TAG)
    rezultati[0] = pocetni_broj
    print(f"Rank 0, broj {pocetni_broj}", flush=True)
    print("Ispis niza :", flush=True)
    print(" ".join(map(str, rezultati)), flush=True)
else:
    primljeni = comm.recv(source=rank - 1, tag=VALUE_TAG)
    odabir = rng.randrange(len(funkcije))
    broj = funkcije[odabir](primljeni)
    print(
        f"Rank {rank}, odabir {odabir}, primljeni {primljeni}, broj {broj}",
        flush=True,
    )

    if rank < comm.size - 1:
        comm.send(broj, dest=rank + 1, tag=VALUE_TAG)

    if rank == comm.size - 1:
        rezultati = [0] * comm.size
    else:
        rezultati = comm.recv(source=rank + 1, tag=RESULTS_TAG)

    rezultati[rank] = broj
    comm.send(rezultati, dest=rank - 1, tag=RESULTS_TAG)