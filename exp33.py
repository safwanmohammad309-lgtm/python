class time:
    def __init__(self, hour=0, minute=0, second=0):
        self.__hour = hour
        self.__minute = minute
        self.__second = second

    def display(self):
        return f"{self.__hour:02d}:{self.__minute:02d}:{self.__second:02d}"

    def __add__(self, other):
        total_seconds = self.__second + other.__second
        total_minutes = self.__minute + other.__minute + total_seconds // 60
        total_hours = self.__hour + other.__hour + total_minutes // 60

        final_seconds = total_seconds % 60
        final_minutes = total_minutes % 60
        final_hours = total_hours % 24

        return time(final_hours, final_minutes, final_seconds)


t1 = time(2, 45, 50)
t2 = time(1, 20, 30)
t3 = t1 + t2

print("time 1:", t1.display())
print("time 2:", t2.display())
print("sum of time 1 and time 2:", t3.display())

