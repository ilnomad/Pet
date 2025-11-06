class itadoriyuji:
    def blackflash(ceoutput):
        ceoutput=1.2*ceoutput
        print(ceoutput)
    def __init__(self, name, money, inventory, techniques):
        self.name=name
        self.money=money
        self.inventory=inventory
        self.techniquelist=techniques
    def buy(self, item):
        self.inventory.append(item)
        print(self.inventory)
    def imbue(self, techniques):
        self.techniquelist.append(techniques)
class incarnatedsorcerers:
    def __init__(self,name,dismay,sadness):
        self.__name__=name
        self.__dismay__=dismay
        self.__sadness__=sadness
    def abandon(self,milesfromhome):
        dismay=milesfromhome*2
        print(f"New dismay: {dismay}")
    def sadness(self,dismay,sadness):
        sadness+=dismay
        print(f"Total sadness: {sadness}")
    
sukuna=incarnatedsorcerers("sukuna",100,300)
sukuna.abandon(100)
sukuna.sadness(200,200)