import cadquery as cq

class CoV:
    def __init__(self, r1, r2, distance, height):
        self.r1 = r1
        self.r2 = r2
        self.distance = distance
        self.height = height
        self.result = self.create_coil()

    def create_coil(self):
        # Create the first circle
        coil = (cq.Workplane('XY').circle(self.r1))
        # Move to the position of the second circle and create it
        coil = coil.union(cq.Workplane('XY').move(self.distance, 0).circle(self.r2))
        # Create the rectangle
        rect = (cq.Workplane('XY').move(self.r1, 0).lineTo(self.distance - self.r2, 0).lineTo(self.distance - self.r2, self.height).lineTo(self.r1, self.height).close())
        # Add the rectangle to the coil
        coil = coil.union(rect)
        # Extrude the coil
        coil = coil.extrude(self.height)
        return coil

# Define the parameters
r1 = 0.485133 / 2
r2 = 0.157385 / 2
distance = 0.993343 - r1 - r2
height = 0.243343

cov = CoV(r1, r2, distance, height)
cov.result.val().exportStl('CoV.stl')