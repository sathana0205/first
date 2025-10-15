def show_all(*args,**kwargs):
    print("positional argument(arguments):",args)
    print("keyword argument(kwargs):",kwargs)
    
show_all(10,20,30,name="alice",age=25,city="chennai")