import time
from typing import List, Tuple

def bubble_sort(arr: List[int]) -> Tuple[List[int], int, int, float]:
    """
    Implementasi Bubble Sort dengan tracking
    Mengembalikan: (sorted_array, perbandingan, pertukaran, waktu_eksekusi)
    """
    n = len(arr)
    sorted_arr = arr.copy()
    comparisons = 0
    swaps = 0
    
    start_time = time.perf_counter()
    
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            comparisons += 1
            if sorted_arr[j] > sorted_arr[j + 1]:
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
                swapped = True
                swaps += 1
        
        if not swapped:
            break
    
    execution_time = time.perf_counter() - start_time
    
    return sorted_arr, comparisons, swaps, execution_time

def bubble_sort_step_by_step(arr: List[int]):
    """Menampilkan proses bubble sort langkah demi langkah"""
    print("\n" + "=" * 60)
    print("PROSES BUBBLE SORT LANGKAH DEMI LANGKAH")
    print("=" * 60)
    
    n = len(arr)
    sorted_arr = arr.copy()
    
    print(f"Array awal: {sorted_arr}")
    print("-" * 60)
    
    for i in range(n):
        print(f"\nPASS {i + 1}:")
        swapped = False
        
        for j in range(0, n - i - 1):
            print(f"  Bandingkan posisi {j}[{sorted_arr[j]}] > {j+1}[{sorted_arr[j+1]}]?", end=" ")
            
            if sorted_arr[j] > sorted_arr[j + 1]:
                print("YA → TUKAR")
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
                swapped = True
                print(f"    Array setelah pertukaran: {sorted_arr}")
            else:
                print("TIDAK → TETAP")
        
        print(f"\n  Hasil setelah Pass {i + 1}: {sorted_arr}")
        
        if not swapped:
            print(f"\n  ✓ Tidak ada pertukaran pada Pass {i + 1} → ARRAY SUDAH TERURUT!")
            break
    
    print("-" * 60)
    print(f"Array akhir yang terurut: {sorted_arr}")
    return sorted_arr

def get_user_input():
    """Mendapatkan input dari user dengan berbagai opsi"""
    print("\n" + "=" * 60)
    print("INPUT DATA UNTUK BUBBLE SORT")
    print("=" * 60)
    
    print("\nPILIHAN INPUT:")
    print("1. Input manual angka satu per satu")
    print("2. Input dengan pemisah (spasi/koma)")
    print("3. Generate angka acak")
    print("4. Contoh data (best/worst/average case)")
    
    choice = input("\nPilih metode input (1-4): ").strip()
    
    if choice == "1":
        return input_manual()
    elif choice == "2":
        return input_with_separator()
    elif choice == "3":
        return generate_random()
    elif choice == "4":
        return example_data()
    else:
        print("Pilihan tidak valid, menggunakan input manual...")
        return input_manual()

def input_manual():
    """Input angka satu per satu"""
    numbers = []
    print("\n--- INPUT MANUAL ---")
    print("Masukkan angka satu per satu (ketik 'selesai' untuk berhenti):")
    
    count = 1
    while True:
        value = input(f"Angka ke-{count}: ").strip()
        
        if value.lower() == 'selesai':
            if len(numbers) == 0:
                print("Minimal masukkan 1 angka!")
                continue
            break
        
        try:
            num = int(value)
            numbers.append(num)
            count += 1
        except ValueError:
            print("Masukkan angka yang valid!")
    
    return numbers

def input_with_separator():
    """Input dengan pemisah"""
    print("\n--- INPUT DENGAN PEMISAH ---")
    print("Contoh format: 64 34 25 12 22")
    print("Atau: 64,34,25,12,22")
    
    while True:
        input_str = input("\nMasukkan angka (pisahkan dengan spasi atau koma): ").strip()
        
        if not input_str:
            print("Input tidak boleh kosong!")
            continue
        
        # Ganti koma dengan spasi, lalu split
        input_str = input_str.replace(',', ' ')
        numbers_str = input_str.split()
        
        numbers = []
        valid = True
        
        for num_str in numbers_str:
            try:
                numbers.append(int(num_str))
            except ValueError:
                print(f"'{num_str}' bukan angka yang valid!")
                valid = False
                break
        
        if valid and numbers:
            return numbers
        else:
            print("Coba lagi dengan angka yang valid...")

def generate_random():
    """Generate angka acak"""
    import random
    
    print("\n--- GENERATE ANGKA ACAK ---")
    
    while True:
        try:
            n = int(input("Masukkan jumlah angka yang diinginkan: "))
            if n <= 0:
                print("Jumlah harus lebih dari 0!")
                continue
            
            min_val = int(input("Nilai minimum: "))
            max_val = int(input("Nilai maksimum: "))
            
            if min_val > max_val:
                min_val, max_val = max_val, min_val
            
            numbers = [random.randint(min_val, max_val) for _ in range(n)]
            print(f"\nAngka acak yang dihasilkan: {numbers}")
            return numbers
        except ValueError:
            print("Masukkan angka yang valid!")

def example_data():
    """Data contoh untuk berbagai skenario"""
    print("\n--- CONTOH DATA ---")
    print("1. Best Case (sudah terurut): [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]")
    print("2. Worst Case (terurut terbalik): [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]")
    print("3. Average Case (acak): [64, 34, 25, 12, 22, 11, 90, 88, 45, 33]")
    print("4. Dengan duplikat: [5, 2, 8, 2, 5, 1, 8, 1, 3, 7]")
    
    choice = input("\nPilih contoh data (1-4): ").strip()
    
    if choice == "1":
        return [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    elif choice == "2":
        return [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    elif choice == "3":
        return [64, 34, 25, 12, 22, 11, 90, 88, 45, 33]
    elif choice == "4":
        return [5, 2, 8, 2, 5, 1, 8, 1, 3, 7]
    else:
        print("Pilihan tidak valid, menggunakan average case...")
        return [64, 34, 25, 12, 22, 11, 90, 88, 45, 33]

def display_results(original: List[int], 
                   sorted_arr: List[int], 
                   comparisons: int, 
                   swaps: int, 
                   exec_time: float,
                   n: int):
    """Menampilkan hasil sorting dengan analisis"""
    
    print("\n" + "=" * 60)
    print("HASIL SORTING DAN ANALISIS")
    print("=" * 60)
    
    print(f"\nArray awal: {original}")
    print(f"Array terurut: {sorted_arr}")
    print(f"Jumlah elemen (n): {n}")
    print("-" * 60)
    
    print("\nSTATISTIK PROSES:")
    print(f"Total perbandingan: {comparisons}")
    print(f"Total pertukaran: {swaps}")
    print(f"Waktu eksekusi: {exec_time:.8f} detik")
    print("-" * 60)
    
    print("\nANALISIS TIME COMPLEXITY:")
    
    # Tentukan tipe kasus
    is_sorted = all(sorted_arr[i] <= sorted_arr[i+1] for i in range(n-1))
    is_reverse_sorted = all(sorted_arr[i] >= sorted_arr[i+1] for i in range(n-1))
    
    if is_sorted and comparisons == n-1:
        print("✓ BEST CASE (O(n)) - Array sudah terurut")
        print(f"  Perbandingan aktual: {comparisons}")
        print(f"  Perbandingan ideal (n-1): {n-1}")
    elif is_reverse_sorted:
        print("✗ WORST CASE (O(n²)) - Array terurut terbalik")
        ideal_comparisons = n * (n - 1) // 2
        print(f"  Perbandingan aktual: {comparisons}")
        print(f"  Perbandingan worst case (n(n-1)/2): {ideal_comparisons}")
        efficiency = (comparisons / ideal_comparisons * 100) if ideal_comparisons > 0 else 100
        print(f"  Efisiensi: {efficiency:.1f}% dari worst case")
    else:
        print("~ AVERAGE CASE (O(n²)) - Array acak")
        avg_comparisons = n * (n - 1) // 4  # Rata-rata
        print(f"  Perbandingan aktual: {comparisons}")
        print(f"  Perbandingan rata-rata (n(n-1)/4): ~{avg_comparisons}")
    
    print("\nEFISIENSI ALGORITMA:")
    max_comparisons = n * (n - 1) // 2
    if max_comparisons > 0:
        efficiency_percent = (1 - comparisons / max_comparisons) * 100
        print(f"Efisiensi dibanding worst case: {efficiency_percent:.1f}% lebih baik")
    
    # Space complexity
    print("\nSPACE COMPLEXITY: O(1)")
    print("  - Menggunakan memori tambahan konstan")
    print("  - Hanya variabel temporari untuk pertukaran")

def main():
    """Program utama"""
    print("=" * 60)
    print("PROGRAM BUBBLE SORT DENGAN INPUT USER")
    print("=" * 60)
    
    while True:
        # Dapatkan input dari user
        data = get_user_input()
        
        if not data:
            print("Data kosong! Silakan coba lagi.")
            continue
        
        print(f"\nData yang akan di-sort: {data}")
        print(f"Jumlah elemen: {len(data)}")
        
        # Tampilkan menu opsi
        print("\nPILIHAN TAMPILAN:")
        print("1. Tampilkan hasil akhir saja")
        print("2. Tampilkan proses langkah demi langkah")
        
        display_choice = input("Pilih opsi (1-2): ").strip()
        
        if display_choice == "2":
            # Proses langkah demi langkah
            sorted_data = bubble_sort_step_by_step(data)
            
            # Lakukan sorting lagi untuk mendapatkan statistik
            sorted_data, comparisons, swaps, exec_time = bubble_sort(data)
            display_results(data, sorted_data, comparisons, swaps, exec_time, len(data))
        else:
            # Hanya hasil akhir
            sorted_data, comparisons, swaps, exec_time = bubble_sort(data)
            display_results(data, sorted_data, comparisons, swaps, exec_time, len(data))
        
        # Tanya apakah ingin mengulang
        print("\n" + "=" * 60)
        repeat = input("Apakah ingin mengulang dengan data baru? (y/n): ").strip().lower()
        if repeat != 'y' and repeat != 'ya':
            break
    
    print("\n" + "=" * 60)
    print("TERIMA KASIH TELAH MENGGUNAKAN PROGRAM BUBBLE SORT")
    print("=" * 60)

def quick_test():
    """Fungsi untuk testing cepat"""
    print("\n--- QUICK TEST ---")
    test_cases = [
        ("Best Case", [1, 2, 3, 4, 5]),
        ("Worst Case", [5, 4, 3, 2, 1]),
        ("Average Case", [3, 1, 4, 2, 5]),
        ("Duplikat", [2, 1, 2, 1, 3])
    ]
    
    for name, data in test_cases:
        print(f"\n{name}: {data}")
        sorted_data, comp, swaps, time_taken = bubble_sort(data)
        print(f"Hasil: {sorted_data}")
        print(f"Perbandingan: {comp}, Pertukaran: {swaps}, Waktu: {time_taken:.8f}s")

if __name__ == "__main__":
    try:
        main()
        # Uncomment baris berikut untuk quick test
        # quick_test()
    except KeyboardInterrupt:
        print("\n\nProgram dihentikan oleh user.")
    except Exception as e:
        print(f"\nTerjadi error: {e}")