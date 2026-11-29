from cadquery import cq

# Define the base length and top length of the trapezoid
base_length = 1.49593
top_length = 0.910569
height = 0.382114
x_shift = 0.026423
extrusion_width = 0.589754

class TrapezoidalPrism:
    def __init__(self, base_length, top_length, height, x_shift, extrusion_width):
        self.base_length = base_length
        self.top_length = top_length
        self.height = height
        self.x_shift = x_shift
        self.extrusion_width = extrusion_width

    def create_prism(self):
        # Create the trapezoidal prism
        trap = (cq.Workplane("XY")
                .moveTo(-self.base_length/2 + self.x_shift, -self.height/2)
                .lineTo(self.base_length/2 + self.x_shift, -self.height/2)
                .lineTo(self.top_length/2 + self.x_shift, self.height/2)
                .lineTo(-self.top_length/2 + self.x_shift, self.height/2)
                .close()
                .extrude(self.extrusion_width))
        
        return trap

# Create the trapezoidal prism
trapezoidal_prism = TrapezoidalPrism(base_length, top_length, height, x_shift, extrusion_width)
result = trapezoidal_prism.create_prism()
result.val().exportStl("Const.stl")