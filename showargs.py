# * is a pointer
# * args: is multiple positional args
# def show kwargs(**kwargs):
      # print(kwargs) kwargs-> is keyword arguments
def show(*args):
    print(args)
    
show(10,20,30)



def mani(**k):
    print(k)
mani(name="Alice",age=25,city="chennai")