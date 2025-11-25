+112
Lines changed: 112 additions & 0 deletions
Original file line number	Diff line number	Diff line change
@@ -0,0 +1,112 @@
elevi = ["Ana", "Bogdan", "Carmen", "Darius", "Elena"]
note  = [9,       7,        10,       4,        8]
elev_nou        = "Felix"
nota_elev_nou   = 6
elev_de_sters   = "Darius"
interogari_nume = ["Ana", "Mara", "Elena", "stop"]
absente = [1, 0, 2, 3, 0]   # Fiecare elev are o notă pe aceeași poziție
# A1. Listează elevii cu notele lor
print("A1. Elevii și notele lor:")
for i in range(len(elevi)):
    print(f"{elevi[i]} are nota {note[i]}")
print("-" * 40)
# A2. Nota maximă și minimă
nota_maxima = max(note)
nota_minima = min(note)
# Găsirea elevilor cu aceste note
elevi_max = [elevi[i] for i in range(len(note)) if note[i] == nota_maxima]
elevi_min = [elevi[i] for i in range(len(note)) if note[i] == nota_minima]
print(f"A2. Nota maximă este {nota_maxima}, obținută de: {', '.join(elevi_max)}")
print(f"    Nota minimă este {nota_minima}, obținută de: {', '.join(elevi_min)}")
print("-" * 40)
# A3. Media clasei
media = sum(note) / len(note)
print(f"A3. Media clasei este {media:.2f}")
print("-" * 40)
# A4. Elevii promovați (nota ≥ 5)
print("A4. Elevii promovați:")
for i in range(len(note)):
    if note[i] >= 5:
        print(f"{elevi[i]} (nota {note[i]})")
print("-" * 40)
# B5. +1 punct fiecărei note (max 10)
for i in range(len(note)):
    note[i] = min(note[i] + 1, 10)
print("B5. Note după +1 punct:", note)
print("-" * 40)
# B6. Adaugă elevul nou
elevi.append(elev_nou)
note.append(nota_elev_nou)
print("B6. După adăugarea lui Felix:")
print("Elevi:", elevi)
print("Note:", note)
print("-" * 40)
# B7. Șterge elevul predefinit
if elev_de_sters in elevi:
    poz = elevi.index(elev_de_sters)
    elevi.pop(poz)
    note.pop(poz)
    print(f"B7. Elevul {elev_de_sters} a fost șters.")
else:
    print(f"B7. Elevul {elev_de_sters} nu există în listă.")
print("Elevi:", elevi)
print("Note:", note)
print("-" * 40)
# B8. Afișează din nou lista actualizată
print("B8. Lista actualizată elev–notă:")
for i in range(len(elevi)):
    print(f"{elevi[i]} are nota {note[i]}")
print("-" * 40)
# C9. Căutări de nume cu while
print("C9. Rezultatele interogărilor:")
i = 0
while i < len(interogari_nume) and interogari_nume[i] != "stop":
    nume = interogari_nume[i]
    if nume in elevi:
        poz = elevi.index(nume)
        print(f"{nume} are nota {note[poz]}")
    else:
        print(f"{nume} nu există în catalog.")
    i += 1
print("-" * 40)
# C10. Număr promovați / respinși
promovati = 0
resinsi = 0
for n in note:
    if n >= 5:
        promovati += 1
    else:
        resinsi += 1
print(f"C10. Promovați: {promovati}, Respinși: {resinsi}")
print("-" * 40)
# C11. Media promovaților
note_promovati = [n for n in note if n >= 5]
if len(note_promovati) > 0:
    media_promovati = sum(note_promovati) / len(note_promovati)
    print(f"C11. Media promovaților este {media_promovati:.2f}")
else:
    print("C11. Nu există elevi promovați.")
print("-" * 40)