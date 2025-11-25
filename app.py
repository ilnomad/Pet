
class pet:
    def __init__(self,name,happinessamount,happinessgain):
        self.__name__=name
        self.__happinessamount__=happinessamount
        self.__happinessgain__=happinessgain
    def play(self,happinessamount):
        game=input(f"What game will you play with {self.__name__}?")
        happinessgain=int(input(f"How much happiness does {self.__name__} get from {game}"))
        happinessamount+=happinessgain
        print(f"You played {game} with {self.__name__}. {self.__name__} gained {happinessgain} happiness.")
        print(f"{self.__name__}'s new happiness: {happinessamount}")
 
a=pet("a",100,300)
a.play(100)