"""Модуль реалізації класів чисельного інтегрування."""


class BaseIntegrator:
    """Базовий клас для чисельного обчислення визначених інтегралів."""

    order = 1   # Порядок точності методу (для правила Рунге) 
    method_name = "Базовий метод"

    def __init__(self, func, a, b, n_max):
        """Ініціалізує підінтегральну функцію та межі інтегрування."""
        if not self.validate_bounds(a, b):
            raise ValueError(f"Нижня межа ({a}) має бути строго меншою за верхню ({b})")
        self.n_check(n_max)   # Перевірка мінімальної кількості розбиттів
        self.func=func   # Підінтегральна функція f(x)
        self.a=float(a)   # Нижня межа інтегрування
        self.b=float(b)   # Верхня межа інтегрування
        self.n_max=int(n_max)   # Максимальна кількість розбиттів

    @classmethod
    def from_dict(cls, func, params):
        """Альтернативний конструктор для створення інтегратора зі словника."""
        if "a" not in params or "b" not in params:
            raise KeyError("Словник параметрів не містить ключ 'a' чи 'b' ")
        n_max=params.get("n_max", 10000)    # Значення за замовчуванням, якщо ключ відсутній
        return cls(func, params["a"], params["b"], n_max)

    @staticmethod
    def n_check(n_max):
        if n_max<4:
            raise ValueError("Кількість ітерацій має бути не меншою за 4")
        return
    
    @staticmethod
    def validate_bounds(a, b):
        """Перевіряє коректність меж інтегрування."""
        return a<b

    def integrate(self, n):
        """Обчислює наближене значення інтеграла для n розбиттів."""
        raise NotImplementedError   # Має бути реалізовано у класах-спадкоємцях

    def adaptive_integrate(self, eps=1e-4, initial_n=2):
        """Знаходить інтеграл із заданою точністю eps за правилом Рунге."""
        if eps<=0:
            raise ValueError("Точність (eps) має бути додатним числом")
        if initial_n<2 or initial_n%2!=0: 
            raise ValueError("Початкове розбиття (initial_n) має бути парним числом")
        n=initial_n
        i_curr=self.integrate(n)   # Початкове наближення інтеграла
        denominator=(2**self.order)-1   # Коефіцієнт Рунге (2^p - 1)
        print(f"n = {n:<2} -> I = {i_curr:.7f}")
        while True:
            i_prev=i_curr   # Перезаписуємо попереднє значення інтеграла            
            n*=2   # Подвоюємо кількість підінтервалів
            i_curr=self.integrate(n)   # Нове наближення інтеграла
            print(f"n = {n:<2} -> I = {i_curr:.7f}")
            error=abs(i_curr-i_prev)/denominator   # Оцінка похибки за Рунге          
            if error<eps:   # Якщо точність досягнута — уточнюємо результат
                i_refined=i_curr+(i_curr-i_prev)/denominator
                return i_refined, n, error
            if self.n_max<=n:   # Зупинка при досягненні ліміту розбиттів
                print(f"{'*'*25}Досягнена максимальна кількість інтерацій{'*'*25}")
                i_refined=i_curr+(i_curr-i_prev)/denominator
                return i_refined, n, error
            

    def __str__(self):
        """Повертає рядкове представлення об'єкта інтегратора."""
        return(f"{self.method_name} на відрізку [{self.a}; {self.b}]" f"(порядок точності O(h^{self.order}))")


class RectangleIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою середніх прямокутників."""

    order = 2
    method_name = "Формула прямокутників"

    def __init__(self, func, a, b, n_max):
        super().__init__(func, a, b, n_max)

    def integrate(self, n):
        h=(self.b-self.a)/n   # Крок розбиття
        total=sum(self.func(self.a+(i+0.5)*h) for i in range(n))   # Сума значень функції в серединах відрізків
        return h*total


class TrapezoidIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою трапецій."""

    order = 2
    method_name = "Формула трапецій"

    def __init__(self, func, a, b, n_max):
        super().__init__(func, a, b, n_max)

    def integrate(self, n):
        h=(self.b-self.a)/n   # Крок розбиття
        endpoints=0.5*(self.func(self.a)+self.func(self.b))   # Крайні вузли
        middle=sum(self.func(self.a+i*h) for i in range(1,n))   # Внутрішні вузли
        return h*(endpoints+middle)


class SimpsonIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою Сімпсона."""

    order = 4
    method_name = "Формула Сімпсона"

    def __init__(self, func, a, b, n_max):
        super().__init__(func, a, b, n_max)

    def integrate(self, n):
        h=(self.b-self.a)/n   # Крок розбиття
        odd_sum=sum(self.func(self.a+i*h) for i in range(1,n,2))   # Непарні вузли 
        even_sum=sum(self.func(self.a+i*h) for i in range(2,n-1,2))   # Парні вузли 
        return (h/3)*(self.func(self.a) + self.func(self.b)+4*odd_sum+2*even_sum)