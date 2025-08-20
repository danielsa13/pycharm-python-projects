# class listnode:
#     def __init__(self, value):
#         self.value = value
#         self.next = None
#
#     def iterate(self, current):
#         while current:
#             print(current.value)
#             current = current.next
#
#     def delete(self, current):
#         value = input("Enter value to be popped")
#         numbers = []
#
#         while current:
#             numbers.append(current.value)
#             current = current.next
#
#         while value not in numbers:
#             while current:
#                 if current.value == value:
#                     current.value = None
#
#
#
#
# listnode1 = listnode(1)
# listnode1.next = listnode(2)
# listnode1.next.next = listnode(3)
# listnode1.next.next.next = listnode(4)
# listnode1.next.next.next.next = listnode(5)
# listnode1.next.next.next.next.next = listnode(6)
#
# listnode1.iterate(listnode1)
# listnode1.delete(listnode1)


import qrcode

data = "I love you ❤️"

qr = qrcode.QRCode(version =1,
                   error_correction=qrcode.constants.ERROR_CORRECT_M,
                   box_size = 10)

qr.add_data(data)
qr.make(fit=True)
img = qr.make_image()
img.save("MYFIRSTqrcode.png")