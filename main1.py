class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def drive(self):
        print(f"The {self.brand} {self.model} is driving.")


class Car(Vehicle):
    def __init__(self, brand, model, doors):
        super().__init__(brand, model)
        # Error handling: Validasi jumlah pintu
        if not isinstance(doors, int) or doors <= 0:
            raise ValueError("Jumlah pintu harus berupa angka bulat positif.")
        self.doors = doors

    def honk(self):
        print("Beep! Beep!")


class Truck(Vehicle):
    def __init__(self, brand, model, load_capacity):
        super().__init__(brand, model)
        # Error handling: Validasi kapasitas muatan saat truk dibuat
        if not isinstance(load_capacity, (int, float)) or load_capacity <= 0:
            raise ValueError("Kapasitas muatan harus berupa angka positif.")
        self.load_capacity = load_capacity

    def load(self, weight):
        # Error handling: Validasi tipe data muatan
        if not isinstance(weight, (int, float)) or weight < 0:
            raise ValueError("Berat muatan harus berupa angka dan tidak boleh negatif.")
            
        # Error handling: Validasi Overload (mencegah muatan melebihi kapasitas)
        if weight > self.load_capacity:
            raise ValueError(f"Overload! Muatan {weight} kg melebihi kapasitas maksimal truk ({self.load_capacity} kg).")
            
        print(f"Loaded {weight} kg.")


def main():
    print("=== Simulasi Kendaraan Dimulai ===\n")
    try:
        # Pembuatan objek dengan data yang valid
        my_car = Car("Toyota", "Innova Reborn", 4)
        my_truck = Truck("Hino", "Dutro", 1000)

        my_car.drive()
        my_car.honk()

        my_truck.drive()
        
        # Skenario 1: Memuat barang dalam batas aman (berhasil)
        print("\n[Skenario 1] Memuat 800 kg ke dalam truk:")
        my_truck.load(800)
        
        # Skenario 2: Memuat barang melebihi kapasitas (memicu error)
        # Sesuai soal aslinya yang memuat 1200kg ke truk berkapasitas 1000kg
        print("\n[Skenario 2] Memuat 1200 kg ke dalam truk:")
        my_truck.load(1200) 

    except ValueError as e:
        # Menangkap dan menampilkan error tanpa membuat program crash
        print(f"--> [ERROR TERDETEKSI]: {e}")
        
    print("\n=== Simulasi Selesai ===")

if __name__ == "__main__":
    main()