# def send_notification(*args, **info):
#     print("Kimga yuborilsin?")

#     for user in args:
#         print("-", user)

#     user = input("Ismni yozing: ")

#     if user not in args:
#         print("Xato ism!")
#         return

#     message = input("Xabarni yozing: ")
#     channel = input("Kanalni tanlang (email / sms / telegram): ")

#     if channel not in ("email", "sms", "telegram"):
#         print("Pashol!")
#         return

#     print()
#     print("Foydalanuvchi:", user)
#     print("Xabar:", message)
#     print("ilova:", channel)
#     print("xabar: bordi")


# send_notification(
#     "azizbek domla",
#     "dostim",
#     "javohir"
# )
####vazifa 2
# class Avtoturargoh:
#     mashinalar_nomeri = (1234, 4321, 5678, 8765)

#     def __init__(self):
#         self.mashinalar = {}

#     def park_car(self, *args):
#         raqam, joy, soat = args

#         if raqam not in self.mashinalar_nomeri:
#             print("Xato: bunday mashina yoqku ogri!")
#             return

#         if joy not in (1, 2, 3):
#             print("Bunday joy yo'q! Faqat 1, 2 yoki 3 parking spacelar bosh oka.")
#             return

#         self.mashinalar[raqam] = [joy, soat]

#         print(raqam, "raqamli mashina")
#         print(joy, "-joyga qo'yildi")
#         print(soat, "soat turadi")

#     def unpark_car(self, raqam):
#         if raqam in self.mashinalar:
#             joy, soat = self.mashinalar[raqam]
#             pul = soat * 5000
#             print("Mashina chiqdi")
#             print("Joydan:", joy)
#             print("Turgan vaqti:", soat, "soat")
#             print("To'lov:", pul, "so'm")
#             del self.mashinalar[raqam]
#         else:
#             print("Mashina topilmadi")

# parking = Avtoturargoh()

# print("Mashinalar nomeri:", parking.mashinalar_nomeri)

# raqam = int(input("Mashina raqamini yozing: "))
# joy = int(input("Qaysi joyga qo'yasiz? (1, 2, 3): "))
# soat = int(input("Necha soat turasiz?: "))

# parking.park_car(raqam, joy, soat)
# print("--- Mashina chiqarilmoqda ---")
# parking.unpark_car(raqam)