class Brand:
    def __init__(self, name, country_of_origin):
        self.name = name
        self.country_of_origin = country_of_origin
    
    def get_brand_info(self):
        return f"Brand: {self.name}, Origin: {self.country_of_origin}"
    
class Yarn(Brand):
    def __init__(self, name, country_of_origin, color, composition):
        # call the parents constructor first
        super().__init__(name, country_of_origin)
    
        self.color = color
        self.composition = composition

    def describe(self):
        print(f"Name:{self.name}, Country: {self.country_of_origin},Color: {self.color},Composition: {self.composition}") 

my_yarn= Yarn("seagull","Kenya","blue","100% acrylic")
my_yarn.describe()
