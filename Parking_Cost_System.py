print("system mohasebe hazine parking")

cars = {}

entrance_free = 20000
hourly_free = 10000

while True:

    print("\n----- MENU PARKING -----")
    print("1. vorod mashin")
    print("2. khoroj mashin")
    print("3. namayesh mashinha")
    print("4. khoroj az barname")

    choice = input("entekhab konid: ")

    if choice == "1":

        plate = input("pelak mashin ra vared konid: ")

        if plate in cars:
            print("in mashin ghablan vared shode")

        else:
            entry_time = float(input("saat vorod mashin: "))

            cars[plate] = {
                "vorod": entry_time,
                "khoroj": None
            }

            print("mashin vared parking shod")

    elif choice == "2":

        plate = input("pelak mashin ra vared konid: ")

        if plate in cars:

            exit_time = float(input("saat khoroj mashin: "))

            entry_time = cars[plate]["vorod"]

            if exit_time <= entry_time:
                print("saat khoroj bayad bishtar az saat vorod bashad")

            else:
                cars[plate]["khoroj"] = exit_time

                hours = exit_time - entry_time

                total = entrance_free + (hours * hourly_free)

                if hours > 8:
                    discount = total * 0.20
                    total = total - discount

                print("saat vorod:", entry_time)
                print("saat khoroj:", exit_time)
                print("modat park:", hours, "saat")
                print("hazine nahayi parking:", total, "tooman")

                del cars[plate]

        else:
            print("in mashin dar parking vojod nadarad")

    elif choice == "3":

        if len(cars) == 0:
            print("parking khali ast")

        else:
            print("mashin haye dakhele parking:")

            for plate in cars:
                print("pelak:", plate)
                print("saat vorod:", cars[plate]["vorod"])

    elif choice == "4":

        print("barname tamam shod")
        break

    else:
        print("entekhab eshtebah ast")
