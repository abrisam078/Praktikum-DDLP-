import math 

def main():
    print("program menghitung luas dan keliling lingkaran")
    r=float (input("masukkan nilai jari-jari"))
    luas=math.pi*r**2
    keliling=2*math.pi*r
    print(f"luas lingkaran:{luas}")
    print(f"keliling lingkaran:{keliling}")
if __name__=="__main__":
    main()

  