# Muljator za Android

Igra je u `www/index.html`. GitHub sam pravi aplikaciju poslije svake izmjene na grani `main`.

## Probna aplikacija
Actions > Napravi aplikaciju > zadnje pokretanje > `muljator-probna-apk`.

## Ključ za Google Play (samo jednom)
1. Settings > Secrets and variables > Actions > New repository secret: `KEY_PASSWORD`, lozinka po izboru. Zapiši je.
2. Actions > Napravi kljuc > Run workflow. Skini `kljuc-sacuvaj` u roku od jednog dana.
3. Sadržaj fajla `KEYSTORE_BASE64.txt` dodaj kao tajnu `KEYSTORE_BASE64`.
4. Sačuvaj `muljator.jks` i lozinku na sigurno mjesto. Ne šalji ih nikome.
5. Pokreni "Napravi aplikaciju". Skini `muljator-google-play-aab` i ubaci ga u Play Console.

## Prije objave
- ID aplikacije je `com.muljator.igra`. Poslije prve objave se ne može mijenjati.
- U `prodavnica/politika-privatnosti.html` upiši ime i e-mail, pa stranicu stavi na javnu adresu.
- Ova verzija nema reklame. Kad se dodaju, moraju se promijeniti politika privatnosti i Data safety obrazac.
- Data safety za ovu verziju: aplikacija ne prikuplja i ne dijeli podatke. Sadrži reklame: ne.
