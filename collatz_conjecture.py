def collatz(x: int) -> tuple:
    list_init=[x]
    curr_num=x
    while curr_num!=1:
        if curr_num%2==0:
            curr_num/=2
            list_init.append(int(curr_num))
        else:
            curr_num=curr_num*3+1
            list_init.append(int(curr_num))
    return tuple(list_init)
n=0
while 2==2:
    n+=1
    print(f'{n} ---- {len(collatz(n))} step(s)')
