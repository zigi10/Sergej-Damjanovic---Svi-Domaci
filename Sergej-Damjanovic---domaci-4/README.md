# Mini projekat 3: Testiran i obezbijeđen API

## Analiza rizika i mjere smanjenja

1. **Rizik: Nevalidni ulazni podaci (Injection / Bad Data)**
   - *Opis:* Korisnik može poslati neočekivane podatke (npr. negativnu cijenu ili SQL injection string).
   - *Mjera:* Korištenje Pydantic modela sa strogim validacijama (`Field`, `gt`, `le`) i automatsko odbijanje zahtjeva sa statusom 422.

2. **Rizik: Zastarjele zavisnosti sa poznatim ranjivostima**
   - *Opis:* Biblioteke poput FastAPI ili uvicorn mogu imati sigurnosne propuste u starim verzijama.
   - *Mjera:* Redovno pokretanje `pip-audit` u CI pipeline-u i ažuriranje `requirements.txt`.

3. **Rizik: Hardkodovane tajne (Secrets Leakage)**
   - *Opis:* API ključevi ili lozinke baze podataka mogu slučajno završiti u kodu.
   - *Mjera:* Korištenje environment varijabli (`os.environ`) i alata `bandit` za skeniranje koda prije deploy-a. Nikada ne commit-ovati `.env` fajlove.
