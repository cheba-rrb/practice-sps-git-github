import math


def hypotenuse(a: float, b: float) -> float:
    if a <= 0 or b <= 0:
        raise ValueError("Катеты должны быть положительными числами")
    return math.hypot(a, b)


def get_area(a: float, b: float) -> float:
    if a <= 0 or b <= 0:
        raise ValueError("Катеты должны быть положительными числами")
    return a * b / 2


def main() -> None:
    try:
        a = float(input("Введите первый катет: "))
        b = float(input("Введите второй катет: "))
        print(f"Гипотенуза: {hypotenuse(a, b):.2f}")
        print(f"Площадь: {get_area(a, b):.2f}")
    except ValueError as exc:
        print(f"Ошибка ввода: {exc}")
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()
