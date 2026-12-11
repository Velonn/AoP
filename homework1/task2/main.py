def final_cost(price, quantity, discount):
    subtotal = price * quantity
    discount_sum = subtotal * discount / 100
    return subtotal - discount_sum


def main():
    print(f"До сплати: {final_cost(250, 4, 10):.2f} грн")


if __name__ == "__main__":
    main()
