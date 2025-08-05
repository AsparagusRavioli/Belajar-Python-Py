import pygame

## Init
pygame.init() # untuk menjalankan game engine nya

# Variable running game 
running = True # menjaga agar aplikasi nya tetap berjalan | Engine nya

# Membuat display surface 
window_lebar = 500
window_panjang = 500
window = pygame.display.set_mode((window_lebar,window_panjang))

# Posisi
# Parameter untuk gamenya
x = 250
y = 250

# ukuran 
# Parameter untuk gamenya
panjang = 20
lebar = 25

# Speed
# Parameter untuk gamenya
speed = 5

# menjaga agar aplikasi nya tetap berjalan | Engine nya
while running:
    pygame.time.delay(10)
    
    # user input, database input
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
# menjaga agar aplikasi nya tetap berjalan | Engine nya
            
    # Ambil semua keyboard press
    keys = pygame.key.get_pressed()
    
    # Ambil ke kiri
    if keys [pygame.K_LEFT] and x > 0:
        x -= speed
        
    # Ambil ke kanan
    if keys [pygame.K_RIGHT] and x < 500-lebar:
        x += speed
        
    # Ambil ke bawah
    if keys [pygame.K_DOWN] and y < window_panjang-panjang:
        y += speed
        
    # Ambil ke atas
    if keys [pygame.K_UP] and y > 0:
        y -= speed


    # update assets
    window.fill((255,255,255)) # untuk color background
    pygame.draw.rect(window,(255,0,0),(x,y,lebar,panjang))# Untuk membuat kotaknya
    # render ke display
    pygame.display.update() # Menampilkan asset baru yang kita buat