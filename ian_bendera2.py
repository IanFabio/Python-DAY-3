import turtle

# Konfigurasi layar
screen = turtle.Screen()
screen.title("Bendera Indonesia - Turtle Python")

t = turtle.Turtle()
t.speed(3)

def buat_persegi_panjang(warna, lebar, tinggi):
    t.fillcolor(warna)
    t.begin_fill()
    for _ in range(2):
        t.forward(lebar)
        t.left(90)
        t.forward(tinggi)
        t.left(90)
    t.end_fill()

# Gambar bagian Merah (Atas)
t.penup()
t.goto(-150, 0) # Posisi awal
t.pendown()
buat_persegi_panjang("black", 300, 100)

# Gambar bagian Putih (Bawah)
t.penup()
t.goto(-150, -100)
t.pendown()
buat_persegi_panjang("blue", 300, 100)

# Sembunyikan turtle setelah selesai
t.hideturtle()
screen.mainloop()