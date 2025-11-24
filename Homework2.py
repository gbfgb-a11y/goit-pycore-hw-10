from collections import deque
import re

dq = deque()

def main_prove(thing):
    count = 0
    for _ in thing:
        if _ == ' ':
            pass
        else:
            dq.append(_)

    if len(dq) % 2 == 0:

        length = len(dq)//2

        for i in range(len(dq)//2):

            rt = dq.pop()
            lt = dq.popleft()

            if rt == lt:
                count+=1

        if count == length and count != False:
            print('Given word is polyndrome.')
        else:
            print('Given word is not polyndrome.')
    else:
        length = (len(dq)-1)//2

        for i in range((len(dq)-1)//2):

            rt = dq.pop()
            lt = dq.popleft()

            if rt == lt:
                count+=1

        if count == length:
            print('Given word is polyndrome.')
        else:
            print('Given word is not polyndrome.')
    dq.clear()

while True:
    user_input = input('Write your word request or ( <exit>  to exit ): ')
    main_prove(user_input)


