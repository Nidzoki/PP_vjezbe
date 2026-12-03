"""Vježba 9, zadatak 2: zaposlenici.

Tekst zadatka: ../Vjezba9_upute.html, zadatak 2.
Pokretanje: uv run mpiexec -n 4 python -u zadatak2_zaposlenici.py
"""
from dataclasses import dataclass

from mpi4py import MPI


@dataclass
class Zaposlenik:
    ime: str
    placa: int
    radni_staz: int


comm = MPI.COMM_WORLD
rank = comm.rank

EMPLOYEES_TAG = 0
RESULT_TAG = 1

if rank == 0:
    zaposlenici = [
        Zaposlenik("Ana", 1500, 10),
        Zaposlenik("Petar", 1800, 7),
        Zaposlenik("Marija", 2000, 25),
        Zaposlenik("Ivan", 1200, 3),
        Zaposlenik("Lucija", 1300, 1),
    ]

    broj_radnika = comm.size - 1
    osnovni_broj, ostatak = divmod(len(zaposlenici), broj_radnika)
    pocetak = 0
    for radnik in range(1, comm.size):
        broj = osnovni_broj + (1 if radnik <= ostatak else 0)
        kraj = pocetak + broj
        comm.send(zaposlenici[pocetak:kraj], dest=radnik, tag=EMPLOYEES_TAG)
        pocetak = kraj

    ukupno = 0
    for radnik in range(1, comm.size):
        ukupno += comm.recv(source=radnik, tag=RESULT_TAG)
    print(f"Konacni rezultat:> {ukupno}", flush=True)
else:
    zaposlenici = comm.recv(source=0, tag=EMPLOYEES_TAG)
    rezultat = 0
    for zaposlenik in zaposlenici:
        iznos = zaposlenik.radni_staz * 12 * zaposlenik.placa
        rezultat += iznos
        print(
            f"R-{rank}: {zaposlenik.ime}, placa {zaposlenik.placa}, "
            f"radni staz {zaposlenik.radni_staz}, rezultat {iznos}",
            flush=True,
        )
    comm.send(rezultat, dest=0, tag=RESULT_TAG)
