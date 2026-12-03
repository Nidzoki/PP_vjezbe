"""Vježba 9, zadatak 5: pogađanje broja u 10 krugova.

Tekst zadatka: ../Vjezba9_upute.html, zadatak 5.
Pokretanje: uv run mpiexec -n 4 python -u zadatak5_pogadanje_10_krugova.py
"""
import random
import time

from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.rank
rng = random.Random(time.time_ns() * comm.size + rank)

BROJ_KRUGOVA = 10
POKUSAJ_TAG = 0

if rank == 0:
    zamisljeni_broj = rng.randint(1, 100)
    povijest = []

    for krug in range(BROJ_KRUGOVA):
        pokusaji = [0] * (comm.size - 1)
        comm.send(pokusaji, dest=1, tag=POKUSAJ_TAG)
        pokusaji = comm.recv(source=comm.size - 1, tag=POKUSAJ_TAG)
        povijest.append(pokusaji)

        print(f"Pokusaj {krug}:> ", flush=True)
        print("\t".join(map(str, pokusaji)), flush=True)

    pogodci = [
        sum(1 for pokusaj in povijest if pokusaj[rank - 1] == zamisljeni_broj)
        for rank in range(1, comm.size)
    ]
    najvise_pogodaka = max(pogodci)

    if najvise_pogodaka > 0:
        pobjednik = pogodci.index(najvise_pogodaka) + 1
        print(
            f"Pobjednik je proces s rankom {pobjednik} koji je broj "
            f"{zamisljeni_broj} pogodio {najvise_pogodaka} puta."
        )
    else:
        prosjeci = [
            sum(pokusaj[rank - 1] for pokusaj in povijest) / BROJ_KRUGOVA
            for rank in range(1, comm.size)
        ]
        pobjednik = min(
            range(1, comm.size),
            key=lambda worker_rank: abs(prosjeci[worker_rank - 1] - zamisljeni_broj),
        )
        print(
            f"Pobjednik je proces s rankom {pobjednik} kojemu je srednja "
            f"vrijednost {prosjeci[pobjednik - 1]:.1f} te je time najbliza "
            f"zamisljenom broju {zamisljeni_broj}"
        )
else:
    for _ in range(BROJ_KRUGOVA):
        pokusaji = comm.recv(source=rank - 1, tag=POKUSAJ_TAG)
        pokusaji[rank - 1] = rng.randint(1, 100)

        sljedeci = (rank + 1) % comm.size
        comm.send(pokusaji, dest=sljedeci, tag=POKUSAJ_TAG)
