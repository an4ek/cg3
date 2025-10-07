import tkinter as tk#Импорт библиотеки для создания графического интерфейса
import random
import math


class RasterizationApp: #Объявление класса приложения для растеризации
    def __init__(self, master, cell_size=20, grid_size=40):
    #master - родительское окно
    #cell_size=20 - размер ячейки в пикселях (~2-3мм)
    #grid_size=40 - количество ячеек в сетке

    #Сохранение параметров и вычисление общего размера канвы
        self.master = master
        self.cell_size = cell_size
        self.grid_size = grid_size
        self.canvas_size = cell_size * grid_size
    #Создание холста для рисования:Указание размеров, белый фон, черная рамка толщиной 1 пиксель
        self.canvas = tk.Canvas(master, width=self.canvas_size, height=self.canvas_size,
                                bg='white', highlightthickness=1, highlightbackground="black")
        #Размещение канвы в окне с отступами 10 пикселей
        self.canvas.pack(padx=10, pady=10)

        # Элементы управления/Создание фрейма для кнопок управления
        control_frame = tk.Frame(master)
        control_frame.pack(pady=5)

        #Кнопка "Очистить" - вызывает метод clear_canvas
        tk.Button(control_frame, text="Очистить", command=self.clear_canvas).pack(side=tk.LEFT, padx=5)
        #Кнопка для рисования случайной линии
        tk.Button(control_frame, text="Случайная линия", command=self.draw_random_line).pack(side=tk.LEFT, padx=5)
        #Кнопка для рисования случайной окружности
        tk.Button(control_frame, text="Случайный круг", command=self.draw_random_circle).pack(side=tk.LEFT, padx=5)
        #Кнопка для рисования нескольких линий
        tk.Button(control_frame, text="Несколько линий", command=self.draw_multiple_lines).pack(side=tk.LEFT, padx=5)
        #Кнопка для рисования нескольких окружностей
        tk.Button(control_frame, text="Несколько кругов", command=self.draw_multiple_circles).pack(side=tk.LEFT, padx=5)

        # Сетка рисуется автоматически при запуске
        self.draw_grid()

#Метод рисования сетки
    def draw_grid(self):#Метод для создания сетки из вертикальных и горизонтальных линий
        """Рисует квадратную сетку"""
        for i in range(0, self.grid_size + 1):#Цикл по всем линиям сетки (от 0 до grid_size включительно)
            # Вертикальные линии
            x = i * self.cell_size
            self.canvas.create_line(x, 0, x, self.canvas_size, fill="lightgray", tags="grid")
            # Горизонтальные линии
            y = i * self.cell_size
            self.canvas.create_line(0, y, self.canvas_size, y, fill="lightgray", tags="grid")

#Метод очистки канвы
    def clear_canvas(self):
        """Очищает канву от всех объектов кроме сетки"""
        self.canvas.delete("pixel")#Удаляет все объекты с тегом "pixel" (закрашенные ячейки), но оставляет сетку

#Метод рисования пикселя
    def draw_pixel(self, x, y, color="red"):#Метод для закрашивания одной ячейки сетки как пикселя
        """Закрашивает ячейку сетки"""
        x_pix = x * self.cell_size#Преобразование координат сетки в пиксельные координаты
        y_pix = y * self.cell_size
        #Создание закрашенного прямоугольника:
        #Координаты левого верхнего и правого нижнего углов
        #Заливка указанным цветом
        #Без контура
        #Тег "pixel" для возможности удаления
        self.canvas.create_rectangle(x_pix, y_pix, x_pix + self.cell_size, y_pix + self.cell_size,
                                     fill=color, outline="", tags="pixel")

#Алгоритм растеризации линии
    def draw_line(self, x1, y1, x2, y2, color="blue"):
        dx = x2 - x1 #Вычисление разностей координат
        dy = y2 - y1
        steps = max(abs(dx), abs(dy)) #Определение количества шагов - максимум из Δx и Δy

        if steps == 0: #Обработка случая, когда начальная и конечная точки совпадают
            self.draw_pixel(x1, y1, color)
            return

        x_inc = dx / steps #Вычисление приращений координат на каждом шаге
        y_inc = dy / steps

        x = x1#Инициализация текущих координат
        y = y1

        for i in range(steps + 1):#Цикл по всем шагам (включая конечную точку)
            self.draw_pixel(round(x), round(y), color) #Отрисовка пикселя в текущей позиции (с округлением координат)
            x += x_inc#Переход к следующей позиции
            y += y_inc

#Алгоритм растеризации окружности
    def draw_circle(self, xc, yc, r, color="green"):
        """Рисует окружность"""
        for angle in range(0, 360, 5):  # Цикл по углам от 0 до 360 градусов с шагом 5°
            rad = angle * 3.14159 / 180 #Преобразование угла из градусов в радианы
            x = xc + r * math.cos(rad)#Вычисление координат точки на окружности по параметрическим уравнениям
            y = yc + r * math.sin(rad)
            self.draw_pixel(round(x), round(y), color) #Отрисовка пикселя в вычисленной позиции

#Методы для случайного рисования
    def draw_random_line(self):
        """Рисует случайную линию"""
        x1 = random.randint(0, self.grid_size - 1)#Генерация случайных координат в пределах сетки
        y1 = random.randint(0, self.grid_size - 1)
        x2 = random.randint(0, self.grid_size - 1)
        y2 = random.randint(0, self.grid_size - 1)

        colors = ["blue", "red", "purple", "orange", "brown"]#Выбор случайного цвета из палитры
        color = random.choice(colors)

        self.draw_line(x1, y1, x2, y2, color)
        #Вызов метода рисования линии
        #Аналогично работает draw_random_circle() для окружностей

    def draw_random_circle(self):
        """Рисует случайную окружность"""
        xc = random.randint(5, self.grid_size - 5)
        yc = random.randint(5, self.grid_size - 5)
        r = random.randint(3, 10)

        colors = ["green", "darkgreen", "lime", "teal", "olive"]
        color = random.choice(colors)

        self.draw_circle(xc, yc, r, color)

#Методы множественного рисования
    def draw_multiple_lines(self): #Рисует 5 случайных линий
        """Рисует несколько случайных линий"""
        for _ in range(5):
            self.draw_random_line()

    def draw_multiple_circles(self):#Рисует 5 случайных окружностей
        """Рисует несколько случайных окружностей"""
        for _ in range(5):
            self.draw_random_circle()


def main():
    #Создание главного окна:
    #Установка заголовка
    #Запрет изменения размера окна
    root = tk.Tk()
    root.title("Случайные линии и круги на сетке")
    root.resizable(False, False)

    app = RasterizationApp(root) #Создание экземпляра приложения

    root.mainloop()#Запуск главного цикла обработки событий


if __name__ == "__main__":
    main()