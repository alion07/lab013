def notat_në_fjalë(n: float) -> str:
   
    if n < 5:
        return 'Dobët'
    elif 5 <= n < 7:
        return 'Mjaftueshëm'
    elif 7 <= n < 9:
        return 'Mire'
    elif 9 <= n <= 10:
        return 'Shkëlqyeshëm'
    else:
        return 'Jashtë intervalit'

def eshte_abonuar(kodi: str) -> bool:
  
    return kodi.strip().upper() == 'TIK12'

if __name__ == "__main__":
    try:
        nota = float(input("Jep notën: "))
        kodi = input("Jep kodin: ")
        
        print(f"Nota: {notat_në_fjalë(nota)}")
        if eshte_abonuar(kodi):
            print("Kodi është i vlefshëm!")
        else:
            print("Kodi nuk është i vlefshëm!")
    
    except ValueError:
        print("Gabim: Ju lutem jepni një numër të vlefshëm për notën.")
