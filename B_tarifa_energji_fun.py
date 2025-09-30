def tarifa_energji(kwh: int) -> int:
  
    if kwh < 0:
        return -1
    elif 0 <= kwh <= 100:
        return kwh * 8 + 120
    elif 101 <= kwh <= 300:
        return kwh * 12 + 120
    else:
        return kwh * 15 + 120

if __name__ == "__main__":
    try:
        kwh = int(input("kWh: ")) 
        total = tarifa_energji(kwh) 
        if total == -1:
            print("Gabim: kWh duhet të jetë një vlerë pozitive.")
        else:
            print(f"Totali: {total}")
    except ValueError:
        print("Gabim: Ju lutem jepni një numër të vlefshëm për kWh.")
