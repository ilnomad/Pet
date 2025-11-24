
class pet:
    def __init__(self,name,happinessamount,happinessgain):
        self.__name__=name
        self.__happinessamount__=happinessamount
        self.__happinessgain__=happinessgain
    def play(self,happinessgain):
        happinessamount=happinessgain*2
        print(f"New happiness: {happinessamount}")
    def happiness(self,happinessgain,happinessamount):
        happinessgain+=happinessamount
        print(f"Total happiness: {happinessamount}")
    
a=pet("a",100,300)
a.play(100)
a.happiness(200,200)