import turtle
import colorsys

# Pengaturan layar
screen = turtle.Screen()
screen.bgcolor("black")  # Latar belakang hitam agar warna pelangi kontras
screen.title("Rainbow Spiral - Python Turtle")

t = turtle.Turtle()
t.speed(0)  # Kecepatan paling cepat
t.width(2)

# Jumlah garis yang akan dibuat
jumlah_garis = 360

for i in range(jumlah_garis):
    # Mengonversi warna HSV ke RGB untuk transisi pelangi yang halus
    warna = colorsys.hsv_to_rgb(i / jumlah_garis, 1.0, 1.0)
    t.pencolor(warna)
    
    t.forward(i * 2)    # Panjang garis bertambah tiap iterasi
    t.left(59)          # Sudut belokan (ubah angka ini untuk bentuk berbeda!)

# Sembunyikan turtle dan biarkan jendela tetap terbuka
t.hideturtle()
turtle.done()