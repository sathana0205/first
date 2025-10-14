def calc(oper,*args,**kargs):
    result=0
    if oper=="add":
        result=sum(args)
    elif oper=="sub":
        for num in args[1:]:
            result-=num
    elif oper=="mul":
        result=args[0]
        for num in args:
            result*=num
    return result
        
        
        
        
print(calc("add",10,20,30))
print(calc("sub",100,40,50))
print(calc("mul",2,3,4))

        
