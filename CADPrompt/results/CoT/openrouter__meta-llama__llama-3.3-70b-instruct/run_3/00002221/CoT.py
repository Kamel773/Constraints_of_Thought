from cadquery import cq


class Main:
    def __init__(self):
        # Define the dimensions of the rectangles
        self.length = 0.0625
        self.width = 0.75
        self.height = 0.0034
        
        # Create the first rectangle
        self.rect1 = cq.Workplane('XY').rect(self.width, self.length).extrude(self.height)
        
        # Create the second rectangle
        self.rect2 = cq.Workplane('XY').rect(self.length, self.width).extrude(self.height)
        
        # Position the second rectangle perpendicular to the first one
        self.rect2 = self.rect2.translate((0, self.width, 0))
        
        # Combine the two rectangles into a single part
        self.result = self.rect1.union(self.rect2)
        
        # Save the result as an STL file
        self.result.val().exportStl("CoT.stl")

if __name__ == '__main__':
    Main()