def promo_price(total, payment):
    if total >= 500000 and payment.lower() == "shopeepay":
        return total * 0.9
    return total

# Eksekusi Unit Test / Assertions
assert promo_price(500000, "ShopeePay") == 450000, "Error: Skenario 1 Gagal"
assert promo_price(499999, "ShopeePay") == 499999, "Error: Skenario 3 Gagal"
assert promo_price(550000, "OVO") == 550000, "Error: Skenario 2 Gagal"

print("Semua skenario pengujian BDD sukses dijalankan dan valid!")