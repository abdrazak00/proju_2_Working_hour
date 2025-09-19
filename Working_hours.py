import time
print("Working hours⏱️")
mint=input("Write working hours: ")
mint=int (mint)
total_sec= mint*60
while total_sec>0:
    
    mint=total_sec//60
    sec=total_sec%60
    
    clock=f"{mint:02d}:{sec:02d}"
    print(f"\rWorking hours: {clock}",end="")
    
    time.sleep(1)
    total_sec-=1

print ("\nTake a break, work time is over")