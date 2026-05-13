def kalkulyator(satr):
    satr = satr.replace(" ", "")
    while "(" in satr and ")" in satr:
        bosqich = satr.find("(")
        oxirgi_bosqich = satr.rfind(")")
        ichki_satr = satr[bosqich + 1:oxirgi_bosqich]
        natija = eval(ichki_satr)
        satr = satr[:bosqich] + str(natija) + satr[oxirgi_bosqich + 1:]
    return eval(satr)

print(kalkulyator("3 + 5 * 2"))  # 13
print(kalkulyator("(3 + 5) * 2"))  # 16
print(kalkulyator("10 - 2 + 3 * 4"))  # 26
```

Kodda quyidagilar qo'llangan:

1. `replace(" ", "")` - satr ichidagi bo'shliqlarni o'chiradi.
2. `while "(" in satr and ")" in satr:` - satr ichidagi bo'sh va yopiq bog'ichlar mavjud bo'lgan taqdirda, ichki satrni topish uchun qo'llaniladi.
3. `satr.find("(")` - satr ichidagi birinchi bo'sh bog'ichning indexini qaytaradi.
4. `satr.rfind(")")` - satr ichidagi oxirgi yopiq bog'ichning indexini qaytaradi.
5. `ichki_satr = satr[bosqich + 1:oxirgi_bosqich]` - ichki satrni o'zgartiradi.
6. `natija = eval(ichki_satr)` - ichki satrni bajaradi va natijani qaytaradi.
7. `satr = satr[:bosqich] + str(natija) + satr[oxirgi_bosqich + 1:]` - ichki satrni o'zgartirib, natijani qayta satrga qo'shadi.
8. `return eval(satr)` - oxirgi satrni bajaradi va natijani qaytaradi.
