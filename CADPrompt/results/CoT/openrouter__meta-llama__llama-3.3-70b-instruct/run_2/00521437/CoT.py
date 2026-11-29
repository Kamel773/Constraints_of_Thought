from cadquery import cq

class Main:
    def __init__(self):
        # Define the dimensions of the original rectangle
        self.length = 0.03547
        self.width = 1.27689
        self.height = 0.14188
        
        # Define the dimensions of the holes
        self.hole_length = 0.03547
        self.hole_width = 0.5677508
        self.hole_height = 0.094585
        
        # Define the padding between the holes
        self.padding = 0.047292
        
        # Calculate the position of the holes
        self.hole_position = (self.width - self.hole_width * 2 - self.padding) / 2
        
        # Create the original rectangle
        self.rect = cq.Workplane('XY').rect(self.length, self.width).extrude(self.height)
        
        # Create the holes
        self.hole1 = cq.Workplane('XY').rect(self.hole_length, self.hole_width).extrude(-self.hole_height)
        self.hole2 = self.hole1.translate((0, self.hole_position + self.hole_width + self.padding, 0))
        
        # Cut the holes from the original rectangle
        self.result = self.rect.cut(self.hole1.translate((0, self.hole_position, 0))).cut(self.hole2)
        
        # Translate the final part
        self.final_part = self.result.translate((0, 0.111555, -self.height/2))
        
        # Save the final part as an STL file
        self.final_part.val().exportStl("CoT.stl")

if __name__ == '__main__':
    main = Main()