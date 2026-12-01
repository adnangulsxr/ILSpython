# class RollsRoyce:
#     def __init__(self,colour,interior,):
#         self.colour=colour
#         self.interior=interior
#     def displayColour(self):
#         print(f'The colour of the car is {self.colour}')

#     def displayInterior(self):
#         print(f'The interior of the car is {self.interior}')

# rollsroyce_Phnatom=RollsRoyce("dim red","star constilation")
# rollsroyce_Ghost=RollsRoyce("Turquoise","Alcantara")
# rollsroyce_Phnatom.displayColour()
# rollsroyce_Phnatom.displayInterior()
########################################################################################################
class Phone:
    def __init__(self,Processor,Ram,Operating_system):
        self.Processor=Processor
        self.Ram=Ram
        self.Operating_system=Operating_system
    def displayProcessor(self):
        print(f'The Processor in the device is {self.Processor}')

    def displayRam(self):
        print(f'The Ram of the device is {self.Ram}')

    def displayOperating_system(self):
        print(f'The operating system in the device is {self.Operating_system}')

apple=Phone("M5Pro","16GB","iOS")
apple.displayOperating_system()
apple.displayRam()
apple.displayProcessor()