scelta = ""
#Aggiunge un "." alle migliaia e una "," ai decimali
def formatta_euro(valore):
    return f"{valore:,.2f}".translate(str.maketrans(",.", ".,"))
entrate = []
uscite = []
while scelta != "0":
    #Mostra il menù principale con le opzioni disponibili
    print ("--------------------")
    print ("   GESTIONE CONTI   ")
    print ("--------------------")
    print ("1. Aggiungi entrata" )
    print ("2. Aggiungi uscita"  )
    print ("3. Visualizza riepilogo e saldo")
    print ("0. Esci")
    #Legge la scelta dell'utente
    scelta = input ("Scegli l'opzione:")
    #Controlla la scelta fatta e risponde di conseguenza
    if scelta == "1":
        print()
        #raccoglie i dati di una nuova entrata
        while True:
            testo_importo = input("Importo entrata: ").replace(",", ".")
            try:
                importo = float(testo_importo)
                break
            except ValueError:
                    print("Inserisci un numero valido (es. 12 o 12,50).")
        categoria = input("Categoria: ")
        descrizione = input("Descrizione: ")
        entrate.append([importo, categoria, descrizione])
        print ("Registrata entrata:", importo, "|", categoria, "|", descrizione)
        print()
    elif scelta == "2":
        print()
        #raccoglie i dati di una nuova uscita
        while True:
            testo_importo = input("Importo uscita: ").replace(",", ".")
            try:
                importo = float(testo_importo)
                break
            except ValueError:
                    print("Inserisci un numero valido (es. 12 o 12,50).")
        categoria = input("Categoria: ")
        descrizione = input("Descrizione: ")
        uscite.append([importo, categoria, descrizione])
        print ("Registrata uscita:", importo, "|", categoria, "|", descrizione)
        print()
    elif scelta == "3":
        print()
        #Calcola totale e saldo partendo dalle liste salvate
        print ("=== Entrate ===")
        totale_entrate = 0
        
        for movimento in entrate:
            print(f"{formatta_euro(movimento[0])} | {movimento[1]} | {movimento[2]}")
            totale_entrate = totale_entrate + movimento[0]
            print ("=== Uscite  ===")
            totale_uscite = 0
        for movimento in uscite:
            print (f"{formatta_euro(movimento[0])} | {movimento[1]} | {movimento[2]}")
            totale_uscite = totale_uscite + movimento[0]
        saldo = totale_entrate - totale_uscite
        print ("Totale entrate:", formatta_euro(totale_entrate))
        print ("Totale uscite:", formatta_euro(totale_uscite))
        print ("Saldo attuale:", formatta_euro(saldo))
        print()
    elif scelta == "0":
        print()
        print ("Uscita dal programma")
        print()
    else:
        print ("Opzione non valida, riprova.")
        print()
