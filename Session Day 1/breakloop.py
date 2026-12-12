'''for i in range(1,10):
    if i==3:
        print(i)
        break

        ps: employee processing system that generates emp from 1 to 50
        1) process id using for loop
        2) skip emp id divisible by 5
        3)stop processing immediately if emp id is 37
        4) print only emp id greater than 20.

        logic: use range 1,51
        apply conditions in proper sequence
        break-> highest priority(id==37)
        continue-> skip divisible by 5
        print condition -> id >20'''

for i in range(1,51):
    if(i==37):
        break
    elif(i%5==0):
        continue
    elif(i>20):
        print(i)
    

