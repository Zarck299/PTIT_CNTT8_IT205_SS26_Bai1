#Phân tích:
#Câu 1:
# - Dòng print(f"Chiến binh {w1.name}...") văng lỗi AttributeError bởi vì trong lớp Warrior không gọi các thuộc tính 
# được khởi tạo trong lớp cha Character(name, hp, attack_power) và chỉ có bonus_armor
# - Lập trình viên đã thiếu cú pháp: super().__init__(name, hp, attack_power)
#Câu 2:
# - Nếu không dùng super(). thì ta có thể gọi trực tiếp các thuộc tính trong lớp Warrior
#Câu 3:
# Console sẽ báo:
# TypeError: '>' not supported between instances of 'Warrior' and 'Warrior'
# do Python không tự biết tiêu chí so sánh hai đối tượng do người dùng tự định nghĩa

#Phần code:
# Lớp cha: Nhân vật cơ bản
class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power
class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor
    def __gt__(self, other):
        return self.get_total_power() > other.get_total_power()

w1 = Warrior("Arthur", 1000, 150, 50)      # Tổng sức mạnh = 200
w2 = Warrior("Lancelot", 900, 180, 10)     # Tổng sức mạnh = 190

print(f"Chiến binh {w1.name} xuất trận!")
if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")