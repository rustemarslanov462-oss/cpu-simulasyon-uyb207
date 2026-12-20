# UYB207 Isletim Sistemleri - CPU Cizelgeleme Simulasyonu (FCFS ve Round Robin)

def fcfs_simulasyon(surecler):
    print("\n=== FCFS (First-Come, First-Served) Simulasyonu ===")
    zaman = 0
    toplam_bekleme = 0
    toplam_tamamlanma = 0
    gantt = []

    print(f"{'Surec':<8}{'Calisma(ms)':<14}{'Bekleme(ms)':<14}{'Tamamlanma(ms)':<16}")
    print("-" * 52)

    for ad, sure in surecler:
        bekleme = zaman
        tamamlanma = zaman + sure
        gantt.append((ad, zaman, tamamlanma))
        zaman = tamamlanma

        toplam_bekleme += bekleme
        toplam_tamamlanma += tamamlanma
        print(f"{ad:<8}{sure:<14}{bekleme:<14}{tamamlanma:<16}")

    n = len(surecler)
    print("\nGantt Semasi:")
    for ad, bas, bit in gantt:
        print(f"|  {ad} ({bas}-{bit}ms)  ", end="")
    print("|")

    print(f"\nOrtalama Bekleme Suresi: {toplam_bekleme / n:.2f} ms")
    print(f"Ortalama Tamamlanma Suresi: {toplam_tamamlanma / n:.2f} ms")


def round_robin_simulasyon(surecler, quantum):
    print(f"\n=== Round Robin Simulasyonu (Time Quantum = {quantum} ms) ===")
    kalan = {ad: sure for ad, sure in surecler}
    kuyruk = [ad for ad, _ in surecler]
    zaman = 0
    tamamlanma_zamanlari = {}
    gantt = []

    while kuyruk:
        ad = kuyruk.pop(0)
        calisma = min(quantum, kalan[ad])
        baslangic = zaman
        zaman += calisma
        kalan[ad] -= calisma
        gantt.append((ad, baslangic, zaman))

        if kalan[ad] > 0:
            kuyruk.append(ad)
        else:
            tamamlanma_zamanlari[ad] = zaman

    print(f"{'Surec':<8}{'Calisma(ms)':<14}{'Bekleme(ms)':<14}{'Tamamlanma(ms)':<16}")
    print("-" * 52)

    toplam_bekleme = 0
    toplam_tamamlanma = 0
    for ad, sure in surecler:
        tamamlanma = tamamlanma_zamanlari[ad]
        bekleme = tamamlanma - sure
        toplam_bekleme += bekleme
        toplam_tamamlanma += tamamlanma
        print(f"{ad:<8}{sure:<14}{bekleme:<14}{tamamlanma:<16}")

    n = len(surecler)
    print("\nGantt Semasi:")
    for ad, bas, bit in gantt:
        print(f"| {ad}({bas}-{bit}) ", end="")
    print("|")

    print(f"\nOrtalama Bekleme Suresi: {toplam_bekleme / n:.2f} ms")
    print(f"Ortalama Tamamlanma Suresi: {toplam_tamamlanma / n:.2f} ms")


if __name__ == "__main__":
    # Tum sureclerin varis zamani 0 ms kabul edilmistir
    surec_listesi = [("P1", 8), ("P2", 4), ("P3", 2)]
    zaman_dilimi = 3  # Round Robin quantum suresi

    print("====================================================")
    print("   UYB207 CPU CIZELGELEME SIMULASYONU (PYTHON)")
    print("====================================================")
    fcfs_simulasyon(surec_listesi)
    round_robin_simulasyon(surec_listesi, zaman_dilimi)