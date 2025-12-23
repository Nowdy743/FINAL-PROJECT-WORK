
vat = 0.15

Tourism_levy =0.01

def calculate_bill(price_per_night, nights):
    subtotal = price_per_night * nights
    vat_amount = subtotal * vat
    levy_amount = subtotal * Tourism_levy
    total = subtotal + vat_amount + levy_amount

    return {
        "subtotal": subtotal,
        "vat": vat_amount,
        "tourism_levy": levy_amount,
        "total": total
    }
