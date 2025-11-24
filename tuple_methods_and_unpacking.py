my_tuple = (10, 20, 30, 40, 50)


def main():
    (a, b, *rest) = my_tuple

    print(a, b, rest)

    print("20 appears " + str(my_tuple.count(20)) + " in the tuple.")

    print(my_tuple.index(40))


if __name__ == "__main__":
    main()
