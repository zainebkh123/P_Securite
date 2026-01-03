from bruteforce import brute_force
from scoring import score_text
from frequency import frequency_score
from entropy import entropy_score

DISPLAY_KEYS = 4  # nombre de clés affichées (tous les clés sont calculés mais seulement 4 sont affichés)


def crack_caesar_verbose(ciphertext):
    print("\n[1] Message chiffré :")
    print(ciphertext)

    print("\n[2] Brute-force : génération des clés possibles\n")

    results = brute_force(ciphertext)

    for r in results[:DISPLAY_KEYS]:
        print(f"Clé {r['key']:>2} → {r['plaintext']}")
    print("... (autres clés testées mais non affichées)")

    print("\n[3] Scoring linguistique\n")

    for r in results:
        r["linguistic"] = score_text(r["plaintext"])

    for r in results[:DISPLAY_KEYS]:
        print(f"Clé {r['key']:>2} → Score linguistique = {r['linguistic']}")
    print("...")

    print("\n[4] Analyse fréquentielle\n")

    for r in results:
        r["frequency"] = frequency_score(r["plaintext"])

    for r in results[:DISPLAY_KEYS]:
        print(f"Clé {r['key']:>2} → Score fréquentiel = {r['frequency']:.2f}")
    print("...")

    print("\n[5] Calcul de l'entropie\n")

    for r in results:
        r["entropy"] = entropy_score(r["plaintext"])

    for r in results[:DISPLAY_KEYS]:
        print(f"Clé {r['key']:>2} → Score entropie = {r['entropy']:.2f}")
    print("...")

    print("\n[6] Calcul du score final (combinaison)\n")

    for r in results:
        r["final_score"] = r["linguistic"] + r["frequency"] + r["entropy"]

    for r in results[:DISPLAY_KEYS]:
        print(f"Clé {r['key']:>2} → Total = {r['final_score']:.2f}")
    print("...")

    print("\n[7] Classement final\n")

    results.sort(key=lambda x: x["final_score"], reverse=True)

    for i, r in enumerate(results[:DISPLAY_KEYS], 1):
        print(
            f"{i:>2}. Clé {r['key']:>2} | "
            f"Score = {r['final_score']:.2f} | "
            f"Texte = {r['plaintext']}"
        )
    print("...")

    best = results[0]
    print("\n✅ Résultat final retenu :\n")
    print(f"Clé trouvée : {best['key']}")
    print(f"Texte clair : {best['plaintext']}")
    print(f"Score final : {best['final_score']:.2f}")


if __name__ == "__main__":
    print("=== Cryptanalyse intelligente du chiffre de César ===")
    cipher = input("\nEntrez le message chiffré : ")
    crack_caesar_verbose(cipher)
