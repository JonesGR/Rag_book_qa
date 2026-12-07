from pipeline import build_index, query_system

if __name__ == "__main__":

    print("Budowanie indeksu...")
    build_index("krzyzacy.pdf")

    print("\nSystem gotowy. Zadawaj pytania.\n")

    while True:
        q = input("Pytanie: ")

        if q.lower() == "exit":
            break

        answer = query_system(q)

        print("\nOdpowiedź:")
        print(answer)
        print("\n---\n")