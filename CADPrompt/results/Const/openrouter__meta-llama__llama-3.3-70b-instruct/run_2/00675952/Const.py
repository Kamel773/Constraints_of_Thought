from cadquery import cq

# Define the base length and top length of the trapezoid
base_length = 1.49593
-top_length = 0.910569
height = 0.382114
width = 0.589754
x_offset = 0.026423

class Trapezoid:
    def __init__(self, base_length, top_length, height):
        self.base_length = base_length
        self.top_length = top_length
        self.height = height

    def trapezoid(self):
        # Create the trapezoidal face with specified dimensions
        trap = (cq.Workplane("XY")
                .moveTo(-self.base_length/2, -self.height/2)
                .lineTo(self.base_length/2, -self.height/2)
                .lineTo(self.top_length/2, self.height/2)
                .lineTo(-self.top_length/2, self.height/2)
                .close())
        return trap

class TrapezoidalPrism:
    def __init__(self, base_length, top_length, height, width, x_offset):
        self.base_length = base_length
        self.top_length = top_length
        self.height = height
        self.width = width
        self.x_offset = x_offset

    def trapezoidal_prism(self):
        # Create the trapezoidal face with specified dimensions
        trap = Trapezoid(self.base_length, self.top_length, self.height)
        # Extrude the trapezoidal face to form the prism
        prism = trap.trapezoid().extrude(self.width)
        # Center the trapezoid and shift it along the x-axis
        centered_prism = prism.translate((self.x_offset, 0, 0))
        return centered_prism

# Finalize the trapezoidal prism with all specified constraints
prism = TrapezoidalPrism(base_length, top_length, height, width, x_offset).trapezoidal_prism()
prism.val().exportStl("Const.stl")