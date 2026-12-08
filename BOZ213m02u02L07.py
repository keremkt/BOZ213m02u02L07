def checkset(digs):
    return sorted(list(digs)) == [chr(x + ord('0')) for x in range(1, 10)]


rows = []
for r in range(9):
    rows.append(input("Satır #" + str(r + 1) + ": "))

ok = True

for r in range(9):
    if not checkset(rows[r]):
        ok = False
        break

if ok:
    for c in range(9):
        if not checkset([rows[r][c] for r in range(9)]):
            ok = False
            break

if ok:
    for r in range(0, 9, 3):
        for c in range(0, 9, 3):
            if not checkset(rows[r][c:c + 3] + rows[r + 1][c:c + 3] + rows[r + 2][c:c + 3]):
                ok = False

if ok:
    print("Evet")
else:
    print("Hayır")
