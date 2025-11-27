from collections import deque

stack = deque()

def menu():
    print("\n=== PROGRAM STACK ===")
    print("1. Append")
    print("2. AppendLeft")
    print("3. Pop")
    print("4. PopLeft")
    print("5. Clear")
    print("6. Keluar")

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        data = input("Masukkan data: ")
        stack.append(data)
        print("Stack:", list(stack))

    elif pilihan == "2":
        data = input("Masukkan data: ")
        stack.appendleft(data)
        print("Stack:", list(stack))

    elif pilihan == "3":
        if stack:
            print("Data yg di-pop:", stack.pop())
        else:
            print("Stack kosong!")
        print("Stack:", list(stack))

    elif pilihan == "4":
        if stack:
            print("Data yg di-popleft:", stack.popleft())
        else:
            print("Stack kosong!")
        print("Stack:", list(stack))

    elif pilihan == "5":
        stack.clear()
        print("Stack telah dikosongkan.")

    elif pilihan == "6":
        print("Keluar...")
        break

    else:
        print("Pilihan tidak valid!")
