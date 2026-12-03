"""Vježba 9, zadatak 1: naredba ili podatak.

Tekst zadatka: ../Vjezba9_upute.html, zadatak 1.
Pokretanje: uv run mpiexec -n 3 python -u zadatak1_naredba_ili_podatak.py
"""
from datetime import datetime

from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.rank

COMMAND_TAG = 0
DATA_TAG = 1
STOP_TAG = 2

if rank == 0:
    while True:
        command = input("Unesite ispis, podatak ili kraj: ").strip()

        if command == "ispis":
            comm.send(command, dest=1, tag=COMMAND_TAG)
        elif command == "podatak":
            text = input("Podatak: ")
            comm.send(text, dest=2, tag=DATA_TAG)
        elif command == "kraj":
            comm.send(None, dest=1, tag=STOP_TAG)
            comm.send(None, dest=2, tag=STOP_TAG)
            break
        else:
            print("Nepoznata naredba. Unesite ispis, podatak ili kraj.")
elif rank == 1:
    while True:
        status = MPI.Status()
        comm.recv(source=0, tag=MPI.ANY_TAG, status=status)
        if status.Get_tag() == STOP_TAG:
            break

        now = datetime.now()
        print(f"R-1: {now.day}. {now.month}. {now.year}. {now:%H:%M:%S}", flush=True)
elif rank == 2:
    while True:
        status = MPI.Status()
        text = comm.recv(source=0, tag=MPI.ANY_TAG, status=status)
        if status.Get_tag() == STOP_TAG:
            break

        print(f"R-2: Dobio unos od korisnika:> {text}", flush=True)
