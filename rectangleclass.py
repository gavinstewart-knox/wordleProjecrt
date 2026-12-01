class Rectangle:
    def __init__(self,length,height,color,unit):
        self.length = length
        self.height = height
        self.color = color
        self.units = unit

    def rotate(self):
        tempLength = self.length
        self.length = self.height
        self.height = tempLength

    def describeShape(self):
        print(f"This {self.color} rectangle is {self.length} {self.units} long and {self.height} {self.units} tall")

theRectangle = Rectangle(7,10,"blue","inches")

theRectangle.describeShape()