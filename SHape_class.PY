class rectangle:
    def __init__(self,length,width):
        self.length = length
        self.width = width
    def find_perimeter(self):
         print("The perimetr of this shape is ",self.length + self.length + self.width+self.width)
    def find_area(self):
        print("The area of this spaw is ", self.length * self.width)
    def display(self):
        print("The dimensions of this shape are ",self.length, "which is the length" , self.width, "Which is the width" , self.length + self.length + self.width + self.width,"which is the perimeter" , self.length * self.width, "Which is the area")




R1 = rectangle(5,4)
R1.find_perimeter()
R1.find_area()
R1.display()