# Vježba 9

Početni projekt za studente (Python, mpi4py). Zadaci su opisani u `../Vjezba9_upute.html`. Svaki zadatak je u svojoj datoteci `zadatakN_….py`, a primjeri su u mapi `primjeri/`.

## 1. Instalacija uv-a (jednom po računalu)

[uv](https://docs.astral.sh/uv/) je alat koji za projekt sam instalira odgovarajući Python i sve potrebne pakete. Python ne morate instalirati posebno.

**macOS i Linux** (u terminalu):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Ako nemate `curl`:

```bash
wget -qO- https://astral.sh/uv/install.sh | sh
```

S Homebrewom (macOS):

```bash
brew install uv
```

**Windows** (u PowerShellu):

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

ili s WinGetom:

```powershell
winget install --id=astral-sh.uv -e
```

Nakon instalacije zatvorite i ponovno otvorite terminal, pa provjerite:

```bash
uv --version
```

Ažuriranje uv-a instaliranog na prvi način (instalacijskom skriptom): `uv self update`. Ako ste ga instalirali Homebrewom ili WinGetom, ažurirajte ga tim alatom. (Izvor: [uv, Installation](https://docs.astral.sh/uv/getting-started/installation/).)

## 2. Priprema projekta (jednom po vježbi)

Sve se instalira u **virtualno okruženje**: zasebnu mapu `.venv` unutar mape vježbe, s vlastitim Pythonom i paketima. Python koji možda već imate na računalu i njegovi paketi ostaju netaknuti, a okruženje se briše brisanjem mape `.venv`.

U terminalu uđite u mapu ove vježbe (`Vjezba9`) i pokrenite:

```bash
uv venv --python 3.14
uv sync
```

`uv venv` napravi virtualno okruženje `.venv` s Pythonom 3.14 (ako ga nema, uv ga preuzme; to je najnovija verzija koju mpi4py 4.1.2 podržava). `uv sync` zatim u to okruženje instalira pakete iz datoteke `pyproject.toml`: `mpi4py`, implementaciju MPI-ja i `numpy`. Implementacija MPI-ja je **MPICH** na macOS-u i Linuxu, a **Intel MPI** (`impi-rt`) na Windowsu, kako preporučuju [upute mpi4py-ja](https://mpi4py.readthedocs.io/en/stable/install.html). Ništa se ne instalira izvan mape projekta.

Provjera:

```bash
uv run mpiexec -n 4 python -u primjeri/hello.py
```

Trebaju se ispisati četiri retka, po jedan iz svakog procesa (rankovi 0–3, bilo kojim redom).

## 3. Pokretanje programa

```bash
uv run mpiexec -n 4 python -u zadatak3_lanac_funkcija.py
```

- `uv run` pokreće naredbu u okruženju projekta (`.venv`), pa ga ne treba ručno aktivirati.
- `mpiexec -n 4` pokreće 4 procesa s istim programom. Broj procesa za svaki program naveden je u njegovu zaglavlju.
- `python -u` isključuje međuspremnik ispisa, pa se retci pojavljuju odmah. Retci različitih procesa ipak mogu stići izmiješani: `mpiexec` ih skuplja iz zasebnih procesa.
- Tipkovnicu (`input()`) dobiva samo rank 0.
- Program koji zapne prekida se s Ctrl+C.

Bez uv-a: zasebno conda okruženje `pp` s kanala conda-forge (slajdovi 3 i 4 predavanja 9). Pakete ne instalirajte u globalni Python ni u condino okruženje `base`.

```bash
conda create -n pp -c conda-forge python=3.14 mpi4py mpich numpy
conda activate pp
mpiexec -n 4 python -u primjeri/hello.py
conda deactivate
```

Na Windowsu umjesto `mpich` napišite `impi_rt`. `conda activate pp` vrijedi samo u tom terminalu; u svakom novom terminalu ga ponovite, a `conda deactivate` vas vrati iz okruženja. (Izvori: [uv, Python environments](https://docs.astral.sh/uv/pip/environments/), [conda, Managing environments](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html).)
