# Funkce má mít tyto parametry:
#
# password – povinný řetězec s heslem
# min_length – minimální délka hesla (nepovinný, výchozí hodnota 8)
# require_digit – zda musí heslo obsahovat číslici (nepovinný, výchozí True)
# require_upper – zda musí heslo obsahovat velké písmeno (nepovinný, výchozí True)
# require_symbol – zda musí heslo obsahovat symbol (nepovinný, výchozí False)
# banned_words – seznam zakázaných slov (nepovinný, výchozí None)
# Funkce ověří následující pravidla:
#
# minimální délka hesla (min_length),
# přítomnost alespoň jedné číslice, pokud je require_digit=True,
# přítomnost alespoň jednoho velkého písmene, pokud je require_upper=True,
# přítomnost alespoň jednoho symbolu, pokud je require_symbol=True,
# Za symbol považuj znaky: !@#$%^&*()-_=+[]{};:,.?
#
# heslo nesmí obsahovat žádné slovo ze seznamu banned_words.
# Pokud je banned_words=None, nastav uvnitř funkce vlastní výchozí seznam (např. ['heslo', 'password', '1234']).
#
# Funkce vrátí tři výstupy v tomto pořadí:
#
# is_strong (bool) - True pokud heslo splní všechna aktivní pravidla, jinak False,
# score_percent (int, hodnota 0-100) - procentuální podíl splněných pravidel vůči všem aktivním pravidlům,
# missing_rules (list[str], názvy nesplněných pravidel) - seznam pravidel, která heslo nesplnilo (např. "min_length", "digit", "upper", "symbol", "banned_word").
# Připrav minimálně 4 testovací volání funkce:
#
# čistě poziční,
# mix pozičních a pojmenovaných argumentů,
# volání s vypnutým pravidlem pro symbol,
# volání s vlastním seznamem banned_words.
# Každé volání vypiš přes print(...) a pod výpis krátce napiš, proč je dané volání čitelné (nebo méně čitelné) a jaké jsou výhody nebo nevýhody zvoleného stylu.

def analyze_password(heslo, min_length, symbol):
    missing_rules = []
    if len(heslo) < min_length:
        missing_rules.append("kratke heslo")

    count1 = 0
    for i in heslo:
        if i.isdigit() == True:
            count1 += 1
    if count1 < 1:
        missing_rules.append("heslo neobsahuje cislo")

    count = 0
    for i in heslo:
        if i in symbol:
            count += 1
    if count < 1:
        missing_rules.append("neobsahuje symbol")

    is_strong = len(missing_rules) == 0
    score_percent = 100 - (len(missing_rules)/3) * 100

    if is_strong == True:
        return ("heslo bylo prijato"), is_strong, score_percent
    else:
        return ("heslo nebylo prijato"), is_strong, score_percent, missing_rules


znaky = "!@#$%^&*()-_=+[]{};:,.?"
print(analyze_password(input("zadej heslo:"), 8, znaky))






