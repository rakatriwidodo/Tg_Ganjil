while True:
    print("\nMenu:")
    print("1. A pangkat B")
    print("2. Hitung deret (1 - 2/3 + 5/8 - 13/21 + ...)")
    print("0. Keluar")

    pilihan = int(input("Masukkan pilihan: "))

    if pilihan == 1:
        a = int(input("Masukan suatu bilangan bulat: "))
        b = int(input("Masukan pangkat yang diinginkan: "))

        hasil = 1
        for i in range(1, b + 1):
            hasil *= a
            print(f"Hasil {a} pangkat {i} adalah {hasil}")

    elif pilihan == 2:
        n = int(input("Masukkan jumlah N: "))

        hasil = 0
        pembilang = 1
        penyebut = 1
        tanda = 1

        for i in range(n):
            hasil += tanda * (pembilang / penyebut)

            # update nilai berikutnya
            pembilang = pembilang * 2 + 1
            penyebut = penyebut * 2 + 1
            tanda *= -1  # ganti + jadi -

        print("Hasil deret:", hasil)

    elif pilihan == 0:
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")