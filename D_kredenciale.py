def format_lek(vlera: float) -> str:
   
    return f"{vlera:,.2f} Lek"

if __name__ == "__main__":
    try:
        shuma = float(input("Jep shumën: "))
        
        print(format_lek(shuma))
    
    except ValueError:
        print("Gabim: Ju lutem jepni një numër të vlefshëm për shumën.")
