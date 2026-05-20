class myclass:
    __privatevar = 5
    def __privMeth(self):
        print("I am inside myclass.")
    def hello(self):
        print("privateVar value is: ", myclass.__privatevar)
obj = myclass()
obj.hello()
obj.__privMeth()