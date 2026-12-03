
def main():
    helyesSzavak = []
    with open("corpus.txt", "r") as fajl:
        for sor in fajl:
            sor = sor.strip().split(',')[0]
            if 'j' in sor and 's' in sor and 'u' in sor and 'n' in sor:
                j_index = sor.index('j')
                s_index = sor.index('s')
                u_index = sor.index('u')
                n_index = sor.index('n')
                if j_index < s_index < u_index < n_index:
                    helyesSzavak.append(sor)
    print("A helyes szavak:")
    for szo in helyesSzavak:
        print(szo)

if __name__ == "__main__":
    main()