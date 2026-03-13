import pygame
import tkinter as tk
from tkinter import messagebox
import random
import os
import sys

# ======= GUI Form Pengisian Data Siswa Sebelum Login =======

def show_data_input_window():
    def lanjut_ke_login():
        nama = entry_nama.get()
        absen = entry_absen.get()
        kelas = entry_kelas.get()
        tanggal = entry_tanggal.get()
        guru = entry_guru.get()

        if not all([nama, absen, kelas, tanggal, guru]):
            messagebox.showwarning("Peringatan", "Semua kolom harus diisi!")
            return

        # Simpan data ke variabel global jika diperlukan di game
        global nama_lengkap, nomor_absen, kelas_siswa, hari_tgl, guru_mapel
        nama_lengkap = nama
        nomor_absen = absen
        kelas_siswa = kelas
        hari_tgl = tanggal
        guru_mapel = guru

        data_window.destroy()
        show_login_window()

    # GUI jendela input
    data_window = tk.Tk()
    data_window.title("Form Data Siswa")
    data_window.geometry("350x400")
    data_window.configure(bg="#333333")
    data_window.resizable(False, False)

    tk.Label(data_window, text="Silahkan Isi Data Anda", font=("Helvetica", 14, "bold"), bg="#333333", fg="white").pack(pady=10)

    def create_label_entry(parent, text):
        tk.Label(parent, text=text, bg="#333333", fg="white", font=("Helvetica", 12)).pack()
        entry = tk.Entry(parent, font=("Helvetica", 12))
        entry.pack(pady=5)
        return entry

    entry_nama = create_label_entry(data_window, "Nama Lengkap:")
    entry_absen = create_label_entry(data_window, "Nomor Absen:")
    entry_kelas = create_label_entry(data_window, "Kelas:")
    entry_tanggal = create_label_entry(data_window, "Hari/Tanggal:")
    entry_guru = create_label_entry(data_window, "Guru Mata Pelajaran:")

    # Tombol login besar di bawah
    login_button = tk.Button(
        data_window,
        text="Login",
        font=("Helvetica", 14, "bold"),
        bg="#33cc33",
        fg="white",
        height=2,
        width=20,
        command=lanjut_ke_login
    )
    login_button.pack(pady=14)

    data_window.mainloop()



# ======= Login GUI (Tkinter) =======
def show_login_window():
    def login():
        nonlocal attempts
        username = username_entry.get()
        password = password_entry.get()
        if username == "andika_maulana" and password == "smktelkomjakarta":
            root.destroy()
            start_game()
        else:
            attempts += 1
            if attempts >= 3:
                messagebox.showerror("Login Gagal", "Sudah 3 kali mencoba, program akan keluar.")
                root.destroy()
                sys.exit()
            else:
                messagebox.showerror("Login Gagal", f"Username atau Password salah! Percobaan ke-{attempts}/3")

    def toggle_password():
        if show_password_var.get():
            password_entry.config(show="")
        else:
            password_entry.config(show="*")

    root = tk.Tk()
    root.title("Login Game Ular by @Andika")
    root.geometry("300x220")  # tambah sedikit tinggi untuk checkbox
    root.configure(bg="#222222")
    root.resizable(False, False)

    attempts = 0

    tk.Label(root, text="Username", bg="#222222", fg="white").pack(pady=5)
    username_entry = tk.Entry(root)
    username_entry.pack()

    tk.Label(root, text="Password", bg="#222222", fg="white").pack(pady=5)
    password_entry = tk.Entry(root, show="*")
    password_entry.pack()

    show_password_var = tk.BooleanVar()
    show_password_check = tk.Checkbutton(
        root,
        text="Tampilkan Password",
        variable=show_password_var,
        command=toggle_password,
        bg="#222222",
        fg="white",
        activebackground="#222222",
        activeforeground="white",
        selectcolor="#222222"
    )
    show_password_check.pack(pady=5)

    tk.Button(root, text="Login", command=login, bg="#4CAF50", fg="white").pack(pady=10)
    root.mainloop()


# ======= Snake Game (Pygame) =======
def start_game():
    pygame.init()

    WIDTH, HEIGHT = 640, 480
    CELL_SIZE = 20
    ROWS, COLS = HEIGHT // CELL_SIZE, WIDTH // CELL_SIZE

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Snake Game")

    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)

    WHITE = (255, 255, 255)
    BLUE_START = (0, 100, 255)
    BLUE_END = (0, 180, 255)
    ORANGE = (255, 140, 0)
    RED = (255, 0, 0)
    BLACK = (0, 0, 0)
    GRAY = (40, 40, 40)
    GREEN = (0, 255, 0)
    PINK = (255, 105, 180)

    HIGHSCORE_FILE = "highscore.txt"

    def load_highscore():
        if not os.path.exists(HIGHSCORE_FILE):
            with open(HIGHSCORE_FILE, "w") as f:
                f.write("0")
        with open(HIGHSCORE_FILE, "r") as f:
            return int(f.read())

    def save_highscore(score):
        high = load_highscore()
        if score > high:
            with open(HIGHSCORE_FILE, "w") as f:
                f.write(str(score))

    def draw_text(text, size, color, x, y, center=True):
        font_obj = pygame.font.Font(None, size)
        surface = font_obj.render(text, True, color)
        rect = surface.get_rect()
        if center:
            rect.center = (x, y)
        else:
            rect.topleft = (x, y)
        screen.blit(surface, rect)

    def draw_grid():
        for x in range(0, WIDTH, CELL_SIZE):
            pygame.draw.line(screen, GRAY, (x, 0), (x, HEIGHT))
        for y in range(0, HEIGHT, CELL_SIZE):
            pygame.draw.line(screen, GRAY, (0, y), (WIDTH, y))

    def lerp_color(color_start, color_end, t):
        return tuple([
            int(color_start[i] + (color_end[i] - color_start[i]) * t)
            for i in range(3)
        ])

    def draw_snake_head(x, y, size, frame, direction):
        rect = pygame.Rect(x, y, size, size)
        pygame.draw.rect(screen, BLUE_END, rect)

        eye_radius = size // 6
        eye_x_offset = size // 4
        eye_y_offset = size // 3
        pupil_radius = eye_radius // 2

        if direction == (1, 0):  # kanan
            left_eye = (x + eye_x_offset, y + eye_y_offset)
            right_eye = (x + eye_x_offset, y + size - eye_y_offset)
        elif direction == (-1, 0):  # kiri
            left_eye = (x + size - eye_x_offset, y + eye_y_offset)
            right_eye = (x + size - eye_x_offset, y + size - eye_y_offset)
        elif direction == (0, 1):  # bawah
            left_eye = (x + eye_y_offset, y + size - eye_x_offset)
            right_eye = (x + size - eye_y_offset, y + size - eye_x_offset)
        else:  # atas (0, -1)
            left_eye = (x + eye_y_offset, y + eye_x_offset)
            right_eye = (x + size - eye_y_offset, y + eye_x_offset)

        pygame.draw.circle(screen, WHITE, left_eye, eye_radius)
        pygame.draw.circle(screen, WHITE, right_eye, eye_radius)
        pygame.draw.circle(screen, BLACK, left_eye, pupil_radius)
        pygame.draw.circle(screen, BLACK, right_eye, pupil_radius)

        mouth_size = size // 4
        if direction == (1, 0):
            mouth_rect = pygame.Rect(x + size - mouth_size, y + size//2 - mouth_size//2, mouth_size, mouth_size)
        elif direction == (-1, 0):
            mouth_rect = pygame.Rect(x, y + size//2 - mouth_size//2, mouth_size, mouth_size)
        elif direction == (0, 1):
            mouth_rect = pygame.Rect(x + size//2 - mouth_size//2, y + size - mouth_size, mouth_size, mouth_size)
        else:
            mouth_rect = pygame.Rect(x + size//2 - mouth_size//2, y, mouth_size, mouth_size)
        pygame.draw.rect(screen, RED, mouth_rect)

        if (frame // 15) % 2 == 0:
            tongue_width = mouth_size // 2
            tongue_length = mouth_size
            if direction == (1, 0):
                tongue_rect = pygame.Rect(x + size, y + size//2 - tongue_width//2, tongue_length, tongue_width)
            elif direction == (-1, 0):
                tongue_rect = pygame.Rect(x - tongue_length, y + size//2 - tongue_width//2, tongue_length, tongue_width)
            elif direction == (0, 1):
                tongue_rect = pygame.Rect(x + size//2 - tongue_width//2, y + size, tongue_width, tongue_length)
            else:
                tongue_rect = pygame.Rect(x + size//2 - tongue_width//2, y - tongue_length, tongue_width, tongue_length)
            pygame.draw.rect(screen, PINK, tongue_rect)

    def draw_snake2_head(x, y, size, frame, direction):
        # Kepala hijau terang
        rect = pygame.Rect(x, y, size, size)
        pygame.draw.rect(screen, (0, 255, 0), rect, border_radius=size // 4)

        # Mata besar
        eye_radius = size // 4
        pupil_radius = eye_radius // 2
        if direction == (1, 0):  # kanan
            left_eye = (x + size // 3, y + size // 3)
            right_eye = (x + size // 3, y + size - size // 3)
        elif direction == (-1, 0):  # kiri
            left_eye = (x + size - size // 3, y + size // 3)
            right_eye = (x + size - size // 3, y + size - size // 3)
        elif direction == (0, 1):  # bawah
            left_eye = (x + size // 3, y + size - size // 3)
            right_eye = (x + size - size // 3, y + size - size // 3)
        else:  # atas
            left_eye = (x + size // 3, y + size // 3)
            right_eye = (x + size - size // 3, y + size // 3)
        pygame.draw.circle(screen, WHITE, left_eye, eye_radius)
        pygame.draw.circle(screen, WHITE, right_eye, eye_radius)
        pygame.draw.circle(screen, BLACK, left_eye, pupil_radius)
        pygame.draw.circle(screen, BLACK, right_eye, pupil_radius)

        # Mulut senyum
        mouth_width = size // 2
        mouth_height = size // 6
        if direction in [(1, 0), (-1, 0)]:
            mouth_rect = pygame.Rect(x + size//2 - mouth_width//2, y + size//2, mouth_width, mouth_height)
        else:
            mouth_rect = pygame.Rect(x + size//2 - mouth_width//2, y + size//2, mouth_width, mouth_height)
        pygame.draw.arc(screen, (255, 0, 0), mouth_rect, 3.14, 0, 2)

        # Lidah keluar (animasi)
        if (frame // 15) % 2 == 0:
            tongue_width = size // 8
            tongue_length = size // 2
            if direction == (1, 0):
                tongue_rect = pygame.Rect(x + size, y + size//2 - tongue_width//2, tongue_length, tongue_width)
            elif direction == (-1, 0):
                tongue_rect = pygame.Rect(x - tongue_length, y + size//2 - tongue_width//2, tongue_length, tongue_width)
            elif direction == (0, 1):
                tongue_rect = pygame.Rect(x + size//2 - tongue_width//2, y + size, tongue_width, tongue_length)
            else:
                tongue_rect = pygame.Rect(x + size//2 - tongue_width//2, y - tongue_length, tongue_width, tongue_length)
            pygame.draw.rect(screen, (255, 105, 180), tongue_rect)

    def main_game():
        # Snake 1 (Player 1)
        snake1 = [(5, 5)]
        direction1 = (1, 0)
        # Snake 2 (Player 2)
        snake2 = [(15, 10)]
        direction2 = (-1, 0)

        # 3 buah sekaligus
        fruits = [
            (random.randint(0, COLS - 1), random.randint(0, ROWS - 1)),
            (random.randint(0, COLS - 1), random.randint(0, ROWS - 1)),
            (random.randint(0, COLS - 1), random.randint(0, ROWS - 1)),
        ]
        score1 = 0
        score2 = 0
        high_score = load_highscore()
        frame_count = 0

        running = True
        while running:
            screen.fill(BLACK)
            draw_grid()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            keys = pygame.key.get_pressed()
            # Player 1 (Arrow keys)
            if keys[pygame.K_UP] and direction1 != (0, 1):
                direction1 = (0, -1)
            elif keys[pygame.K_DOWN] and direction1 != (0, -1):
                direction1 = (0, 1)
            elif keys[pygame.K_LEFT] and direction1 != (1, 0):
                direction1 = (-1, 0)
            elif keys[pygame.K_RIGHT] and direction1 != (-1, 0):
                direction1 = (1, 0)
            # Player 2 (WASD)
            if keys[pygame.K_w] and direction2 != (0, 1):
                direction2 = (0, -1)
            elif keys[pygame.K_s] and direction2 != (0, -1):
                direction2 = (0, 1)
            elif keys[pygame.K_a] and direction2 != (1, 0):
                direction2 = (-1, 0)
            elif keys[pygame.K_d] and direction2 != (-1, 0):
                direction2 = (1, 0)

            # Move snakes
            head1 = (snake1[0][0] + direction1[0], snake1[0][1] + direction1[1])
            head2 = (snake2[0][0] + direction2[0], snake2[0][1] + direction2[1])

            # Check collision (self, wall, other snake)
            if (
                head1 in snake1 or head1 in snake2 or
                head1[0] < 0 or head1[0] >= COLS or head1[1] < 0 or head1[1] >= ROWS
            ):
                save_highscore(max(score1, score2))
                return game_over_multi(score1, score2)
            if (
                head2 in snake2 or head2 in snake1 or
                head2[0] < 0 or head2[0] >= COLS or head2[1] < 0 or head2[1] >= ROWS
            ):
                save_highscore(max(score1, score2))
                return game_over_multi(score1, score2)

            snake1.insert(0, head1)
            snake2.insert(0, head2)

            # Fruit eaten
            ate_fruit1 = [i for i, f in enumerate(fruits) if head1 == f]
            ate_fruit2 = [i for i, f in enumerate(fruits) if head2 == f]

            # Jika kedua kepala makan buah yang sama
            eaten_indices = set(ate_fruit1 + ate_fruit2)
            for idx in sorted(eaten_indices, reverse=True):
                if idx in ate_fruit1:
                    score1 += 10
                if idx in ate_fruit2:
                    score2 += 10
                # Ganti buah yang dimakan
                fruits[idx] = (random.randint(0, COLS - 1), random.randint(0, ROWS - 1))

            if not ate_fruit1:
                snake1.pop()
            if not ate_fruit2:
                snake2.pop()

            # Draw fruits
            for fruit in fruits:
                fruit_rect = pygame.Rect(fruit[0] * CELL_SIZE + 3, fruit[1] * CELL_SIZE + 3, CELL_SIZE - 6, CELL_SIZE - 6)
                pygame.draw.ellipse(screen, ORANGE, fruit_rect)

            # Draw snake1 (Player 1: Biru)
            length1 = len(snake1)
            for i, segment in enumerate(snake1[1:], start=1):
                t = i / max(length1 - 1, 1)
                color = lerp_color(BLUE_START, BLUE_END, t)
                pygame.draw.rect(screen, color, (segment[0] * CELL_SIZE, segment[1] * CELL_SIZE, CELL_SIZE, CELL_SIZE))
            draw_snake_head(snake1[0][0] * CELL_SIZE, snake1[0][1] * CELL_SIZE, CELL_SIZE, frame_count, direction1)

            # Draw snake2 (Player 2: Hijau lucu)
            length2 = len(snake2)
            for i, segment in enumerate(snake2[1:], start=1):
                t = i / max(length2 - 1, 1)
                color = lerp_color((0, 180, 0), (0, 255, 0), t)
                pygame.draw.rect(screen, color, (segment[0] * CELL_SIZE, segment[1] * CELL_SIZE, CELL_SIZE, CELL_SIZE))
            draw_snake2_head(snake2[0][0] * CELL_SIZE, snake2[0][1] * CELL_SIZE, CELL_SIZE, frame_count, direction2)

            # Draw scores
            draw_text(f"P1: {score1}", 28, BLUE_END, 10, 10, center=False)
            draw_text(f"P2: {score2}", 28, (0, 255, 0), 10, 40, center=False)
            draw_text(f"High Score: {high_score}", 28, WHITE, WIDTH - 180, 10, center=False)

            pygame.display.flip()
            clock.tick(10)
            frame_count += 1

    # Tambahkan fungsi game_over_multi
    def game_over_multi(score1, score2):
        save_highscore(max(score1, score2))
        high_score = load_highscore()
        button_font = pygame.font.Font(None, 32)

        retry_button = pygame.Rect(WIDTH//2 - 100, HEIGHT//2 + 20, 200, 40)
        exit_button = pygame.Rect(WIDTH//2 - 100, HEIGHT//2 + 70, 200, 40)

        while True:
            screen.fill(BLACK)
            draw_text(" Game Over ", 48, RED, WIDTH // 2, HEIGHT // 2 - 100)
            draw_text(f"P1 Score: {score1}", 36, BLUE_END, WIDTH // 2, HEIGHT // 2 - 40)
            draw_text(f"P2 Score: {score2}", 36, (0, 255, 0), WIDTH // 2, HEIGHT // 2)
            draw_text(f"High Score: {high_score}", 28, WHITE, WIDTH // 2, HEIGHT // 2 + 40)

            pygame.draw.rect(screen, (50, 150, 50), retry_button)
            pygame.draw.rect(screen, (200, 50, 50), exit_button)

            retry_text = button_font.render("Main Lagi", True, WHITE)
            exit_text = button_font.render("Keluar", True, WHITE)
            screen.blit(retry_text, retry_text.get_rect(center=retry_button.center))
            screen.blit(exit_text, exit_text.get_rect(center=exit_button.center))

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if retry_button.collidepoint(event.pos):
                        main_game()
                        return
                    elif exit_button.collidepoint(event.pos):
                        pygame.quit()
                        sys.exit()

    def main_menu():
        while True:
            screen.fill(BLACK)

            # Judul utama
            draw_text(" SNAKE GAME ", 64, BLUE_END, WIDTH // 2, HEIGHT // 2 - 100)

            # Text "by @Andika Maulana" tepat di bawah judul utama, jarak rapat
            font_by = pygame.font.Font(None, 24)
            by_text = "by @Andika Maulana"
            by_surface = font_by.render(by_text, True, WHITE)
            by_rect = by_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 50))
            screen.blit(by_surface, by_rect)

            # Text "Tekan ENTER untuk Mulai"
            text1 = "Tekan ENTER untuk Mulai"
            font1 = pygame.font.Font(None, 36)
            text1_surface = font1.render(text1, True, WHITE)
            text1_rect = text1_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2))

            padding = 10
            # Kotak pertama (untuk "Tekan ENTER untuk Mulai")
            box_width = text1_rect.width + 2 * padding
            box_height = text1_rect.height + 2 * padding
            box_rect1 = pygame.Rect(
                text1_rect.left - padding,
                text1_rect.top - padding,
                box_width,
                box_height
            )
            s1 = pygame.Surface((box_rect1.width, box_rect1.height), pygame.SRCALPHA)
            s1.fill((255, 255, 255, 80))
            screen.blit(s1, (box_rect1.left, box_rect1.top))
            screen.blit(text1_surface, text1_rect)

            # Text "Tekan ESC untuk keluar"
            text2 = "Tekan ESC untuk keluar"
            font2 = pygame.font.Font(None, 36)  # ukuran font sama dengan text1
            text2_surface = font2.render(text2, True, WHITE)

            # Kotak kedua ukurannya sama dengan kotak pertama
            # Tapi posisinya dipisah di bawah kotak pertama dengan jarak 20 px
            box_rect2 = pygame.Rect(
                box_rect1.left,
                box_rect1.bottom + 20,
                box_width,
                box_height
            )
            text2_rect = text2_surface.get_rect(center=(box_rect2.centerx, box_rect2.centery))

            s2 = pygame.Surface((box_rect2.width, box_rect2.height), pygame.SRCALPHA)
            s2.fill((255, 255, 255, 80))
            screen.blit(s2, (box_rect2.left, box_rect2.top))
            screen.blit(text2_surface, text2_rect)

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        main_game()
                        return
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()



    main_menu()

# Start
show_data_input_window()
