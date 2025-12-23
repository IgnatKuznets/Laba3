import tkinter as tk
from tkinter import ttk, messagebox, font
import random
import time

class MemoryGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Игра на запоминание букв")
        self.root.geometry("600x450")
        
        # Фиксированные настройки
        self.sequence_length = 5
        self.display_time = 2000  # мс
        
        # Переменные игры
        self.sequence = []
        self.user_input = ""
        self.score = 0
        self.rounds_played = 0
        self.game_active = False
        
        # Шрифты
        self.big_font = font.Font(family="Arial", size=24, weight="bold")
        self.medium_font = font.Font(family="Arial", size=16)
        self.small_font = font.Font(family="Arial", size=12)
        
        self.setup_ui()
        
    def setup_ui(self):
        # Основной интерфейс
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Заголовок
        title_label = ttk.Label(main_frame, text="ИГРА НА ЗАПОМИНАНИЕ БУКВ", 
                                font=self.big_font)
        title_label.pack(pady=(0, 20))
        
        # Область отображения последовательности
        self.sequence_frame = ttk.LabelFrame(main_frame, text="Последовательность", padding="20")
        self.sequence_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.sequence_label = ttk.Label(self.sequence_frame, text="", 
                                       font=("Courier", 32, "bold"))
        self.sequence_label.pack()
        
        # Область ввода
        input_frame = ttk.LabelFrame(main_frame, text="Ваш ответ", padding="20")
        input_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.input_entry = ttk.Entry(input_frame, font=self.medium_font)
        self.input_entry.pack(fill=tk.X)
        self.input_entry.bind('<Return>', self.check_answer)
        
        # Кнопки управления
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.start_button = ttk.Button(button_frame, text="Начать игру", 
                                      command=self.start_game)
        self.start_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.check_button = ttk.Button(button_frame, text="Проверить", 
                                      command=self.check_answer, state='disabled')
        self.check_button.pack(side=tk.LEFT)
        
        # Панель статистики
        stats_frame = ttk.LabelFrame(main_frame, text="Статистика", padding="10")
        stats_frame.pack(fill=tk.X)
        
        stats_grid = ttk.Frame(stats_frame)
        stats_grid.pack(fill=tk.X)
        
        ttk.Label(stats_grid, text="Счет:", font=self.small_font).grid(row=0, column=0, sticky=tk.W)
        self.score_label = ttk.Label(stats_grid, text="0", font=self.small_font)
        self.score_label.grid(row=0, column=1, sticky=tk.W, padx=(10, 20))
        
        ttk.Label(stats_grid, text="Раундов:", font=self.small_font).grid(row=0, column=2, sticky=tk.W)
        self.rounds_label = ttk.Label(stats_grid, text="0", font=self.small_font)
        self.rounds_label.grid(row=0, column=3, sticky=tk.W)
        
        # Область сообщений
        self.message_label = ttk.Label(main_frame, text="Нажмите 'Начать игру' для старта", 
                                       font=self.small_font, foreground="blue")
        self.message_label.pack()
        
    def generate_sequence(self):
        """Генерация случайной последовательности букв"""
        letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        self.sequence = [random.choice(letters) for _ in range(self.sequence_length)]
        return ''.join(self.sequence)
    
    def start_game(self):
        """Начало новой игры"""
        try:
            self.game_active = True
            self.user_input = ""
            self.input_entry.delete(0, tk.END)
            self.input_entry.config(state='normal')
            self.check_button.config(state='normal')
            self.start_button.config(state='disabled')
            
            sequence = self.generate_sequence()
            self.sequence_label.config(text=sequence)
            self.message_label.config(text="Запоминайте буквы...", foreground="blue")
            
            # Через заданное время скрываем последовательность
            self.root.after(self.display_time, self.hide_sequence)
            
        except Exception as e:
            self.handle_error(f"Ошибка при запуске игры: {str(e)}")
    
    def hide_sequence(self):
        """Скрытие последовательности"""
        self.sequence_label.config(text="?????")
        self.message_label.config(text="Введите запомненные буквы и нажмите Enter", 
                                 foreground="green")
        self.input_entry.focus()
    
    def check_answer(self, event=None):
        """Проверка ответа пользователя"""
        if not self.game_active:
            return
            
        try:
            self.user_input = self.input_entry.get().strip().upper()
            
            if len(self.user_input) != len(self.sequence):
                self.message_label.config(text=f"Введите {len(self.sequence)} букв!", 
                                         foreground="red")
                return
            
            # Проверка правильности
            if self.user_input == ''.join(self.sequence):
                self.score += 10
                self.message_label.config(text="Правильно! +10 очков", 
                                         foreground="green")
            else:
                correct = ''.join(self.sequence)
                self.message_label.config(text=f"Неверно! Правильно: {correct}", 
                                         foreground="red")
            
            self.rounds_played += 1
            self.update_stats()
            
            # Подготовка к следующему раунду
            self.root.after(2000, self.next_round)
            
        except Exception as e:
            self.handle_error(f"Ошибка при проверке ответа: {str(e)}")
    
    def next_round(self):
        """Подготовка к следующему раунду"""
        self.input_entry.delete(0, tk.END)
        self.start_game()
    
    def update_stats(self):
        """Обновление статистики"""
        self.score_label.config(text=str(self.score))
        self.rounds_label.config(text=str(self.rounds_played))
    
    def handle_error(self, error_msg):
        """Обработка ошибок"""
        print(f"Ошибка: {error_msg}")
        messagebox.showerror("Ошибка", error_msg)
        self.message_label.config(text="Произошла ошибка. Попробуйте снова.", 
                                 foreground="red")
    
    def exit_program(self):
        """Выход из программы"""
        if messagebox.askyesno("Выход", "Вы уверены, что хотите выйти?"):
            self.root.destroy()

def main():
    try:
        root = tk.Tk()
        app = MemoryGame(root)
        
        # Обработка закрытия окна
        root.protocol("WM_DELETE_WINDOW", app.exit_program)
        
        # Центрирование окна
        root.update_idletasks()
        width = root.winfo_width()
        height = root.winfo_height()
        x = (root.winfo_screenwidth() // 2) - (width // 2)
        y = (root.winfo_screenheight() // 2) - (height // 2)
        root.geometry(f'{width}x{height}+{x}+{y}')
        
        root.mainloop()
    except Exception as e:
        print(f"Критическая ошибка при запуске: {str(e)}")
        messagebox.showerror("Ошибка запуска", 
                           f"Не удалось запустить программу:\n{str(e)}")

if __name__ == "__main__":
    main()