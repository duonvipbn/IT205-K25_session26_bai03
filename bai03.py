from abc import ABC, abstractmethod

class Champion(ABC):
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self) -> float:
        pass

    def get_combat_power(self) -> float:
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        elif isinstance(other, (int, float)):
            return self.get_combat_power() + other
        return NotImplemented

    def __radd__(self, other):
        return self.__add__(other)

    def __gt__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() > other.get_combat_power()
        return NotImplemented


class Warrior(Champion):
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, shield_bonus: int):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus if shield_bonus >= 0 else 0

    def calculate_skill_damage(self) -> float:
        return self.base_atk * 2 + self.shield_bonus


class Mage(Champion):
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, ability_power: float):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power if ability_power > 0 else 1.0

    def calculate_skill_damage(self) -> float:
        return self.base_atk * self.ability_power


def show_pool(pool: dict):
    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
    print(f"{'Mã':<8} | {'Tên tướng':<18} | {'Hệ':<8} | {'HP':<6} | {'ATK':<6} | {'Chỉ số riêng':<18} | {'Chiến lực'}")
    print("-" * 85)
    for c in pool.values():
        if isinstance(c, Warrior):
            sys_type = "Warrior"
            unique_stat = f"Armor: {c.shield_bonus}"
        else:
            sys_type = "Mage"
            unique_stat = f"AP: {c.ability_power}"
        print(f"{c.champion_id:<8} | {c.name:<18} | {sys_type:<8} | {c.base_hp:<6} | {c.base_atk:<6} | {unique_stat:<18} | {c.get_combat_power():.0f}")
    print("-" * 85)


def add_champion(pool: dict):
    print("\n--- TẠO TƯỚNG MỚI ---")
    print("Chọn Hệ: 1 - Warrior | 2 - Mage")
    choice = input("Lựa chọn của bạn: ").strip()
    if choice not in ("1", "2"):
        print("Lựa chọn hệ không hợp lệ!")
        return

    c_id = input("Nhập mã tướng: ").strip().upper()
    if c_id in pool:
        print(f"Lỗi: Mã tướng [{c_id}] đã tồn tại trong hệ thống!")
        return

    name = input("Nhập tên tướng: ").strip()

    try:
        hp = int(input("Nhập HP: "))
        atk = int(input("Nhập ATK: "))
        if choice == "1":
            armor = int(input("Nhập Armor: "))
            new_champ = Warrior(c_id, name, hp, atk, armor)
        else:
            ap = float(input("Nhập hệ số AP: "))
            new_champ = Mage(c_id, name, hp, atk, ap)
        
        pool[c_id] = new_champ
        print(f"\nThêm tướng thành công!")
        print(f"Mã: {new_champ.champion_id} | Tên: {new_champ.name} | Chiến lực: {new_champ.get_combat_power():.0f}")
    except ValueError:
        print("Lỗi: Nhập sai định dạng số! Thao tác tạo tướng thất bại.")


def compare_champions(pool: dict):
    print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")
    id1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
    id2 = input("Nhập mã tướng thứ hai: ").strip().upper()

    if id1 not in pool:
        print(f"Mã tướng [{id1}] không hợp lệ, hủy thao tác!")
        return
    if id2 not in pool:
        print(f"Mã tướng [{id2}] không hợp lệ, hủy thao tác!")
        return

    c1 = pool[id1]
    c2 = pool[id2]
    type1 = "Warrior" if isinstance(c1, Warrior) else "Mage"
    type2 = "Warrior" if isinstance(c2, Warrior) else "Mage"

    print("\nThông tin so sánh:")
    print(f"{c1.champion_id} - {c1.name} | Hệ: {type1} | Chiến lực: {c1.get_combat_power():.0f}")
    print(f"{c2.champion_id} - {c2.name} | Hệ: {type2} | Chiến lực: {c2.get_combat_power():.0f}")

    if c1 > c2:
        print(f"Kết quả: {c1.champion_id} - {c1.name} mạnh hơn {c2.champion_id} - {c2.name}.")
    elif c2 > c1:
        print(f"Kết quả: {c2.champion_id} - {c2.name} mạnh hơn {c1.champion_id} - {c1.name}.")
    else:
        print("Kết quả: Hai quân cờ có chiến lực hòa nhau.")


def calculate_team_power(pool: dict):
    print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN ---")
    raw_input = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ")
    id_list = [i.strip().upper() for i in raw_input.split(",") if i.strip()]

    if not id_list:
        print("Danh sách trống!")
        return

    print("Danh sách đội hình:")
    team_champions = []
    idx = 1
    for c_id in id_list:
        if c_id not in pool:
            print(f"Mã tướng [{c_id}] không hợp lệ, bỏ qua!")
            continue
        champ = pool[c_id]
        print(f"{idx}. {champ.champion_id} - {champ.name} | Chiến lực: {champ.get_combat_power():.0f}")
        team_champions.append(champ)
        idx += 1

    total_power = sum(team_champions)
    total_val = total_power if isinstance(total_power, (int, float)) else 0
    print(f"Tổng chiến lực đội hình: {total_val:.0f}")


def main():
    champion_pool = {
        "WAR01": Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
        "WAR02": Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
        "MAG01": Mage("MAG01", "Rikkei Wizard", 800, 500, 1.5)
    }

    while True:
        print("\n===== RIKKEI RPG - AUTO-BATTLER MANAGER =====")
        print("1. Hiển thị bể tướng hiện có")
        print("2. Thêm quân cờ mới")
        print("3. So sánh 2 quân cờ")
        print("4. Tính tổng chiến lực đội hình")
        print("5. Thoát chương trình")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            show_pool(champion_pool)
        elif choice == "2":
            add_champion(champion_pool)
        elif choice == "3":
            compare_champions(champion_pool)
        elif choice == "4":
            calculate_team_power(champion_pool)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
            break
        else:
            print("Chức năng không hợp lệ, vui lòng chọn lại!")

if __name__ == "__main__":
    main()