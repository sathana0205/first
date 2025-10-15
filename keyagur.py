def show_all(*args,**kwargs):
    print("positional argument(arguments):",args)
    print("keyword argument(kwargs):",kwargs.items())
    
show_all('kala','jaya','kumar',name="alice",age=25,city="chennai")