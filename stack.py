from collections import deque

stack = deque()

while True:
    print("\n=== MENU STACK ===")
    print("1. Append")
    print("2. AppendLeft")
    print("3. Pop")
    print("4. PopLeft")
    print("5. Clear")
    print("6. Keluar")

    pilih = input("Pilih menu (1-6): ")

    if pilih == "1":
        data = input("Masukkan data: ")
        stack.append(data)
        print("Data ditambahkan:", data)

    elif pilih == "2":
        data = input("Masukkan data: ")
        stack.appendleft(data)
        print("Data ditambahkan di kiri:", data)

    elif pilih == "3":
        if len(stack) > 0:
            print("Data di-pop:", stack.pop())
        else:
            print("Stack kosong!")

    elif pilih == "4":
        if len(stack) > 0:
            print("Data pop kiri:", stack.popleft())
        else:
            print("Stack kosong!")

    elif pilih == "5":
        stack.clear()
        print("Stack dibersihkan!")

    elif pilih == "6":
        print("Keluar program...")
        break

    else:
        print("Pilihan tidak valid!")