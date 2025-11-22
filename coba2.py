number = 0

nama = ["rayyan","indra","mardhani"]

for i in nama:
    number += 1
    print(f"urutan nama ke-{number} adalah{i}")
    
    
baris = 3
kolom = 2

for i in range(baris):
    for j in range(kolom):
        print('x', end='-')
    print('x')
    
def while_loop(number):
    while True :
        if number > 5 :
            print(number)
            number-=1
        else:
            print(number*10)
            return False

while_loop(10)

for i in range(1, 10, 2):
    print(i)