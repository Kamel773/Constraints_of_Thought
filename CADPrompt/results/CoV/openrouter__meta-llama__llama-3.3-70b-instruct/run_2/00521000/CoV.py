import cadquery as cq

class CoV:
    def __init__(self):
        self.outer_diameter = 1.5
        self.inner_diameter = self.outer_diameter - 0.342858
        self.hole_diameter = 0.105429
        self.result = self.create_coil()
        self.export_stl()

    def create_coil(self):
        # Create the coil
        coil = (cq.Workplane("XY").circle(self.outer_diameter/2).extrude(0.01714) - 
                cq.Workplane("XY").circle(self.inner_diameter/2).extrude(0.010714))
        # Create holes
        coil = coil.faces("<Z").workplane().hole(self.hole_diameter/2)
        coil = coil.faces("<Z").workplane().hole(self.hole_diameter/2).rotate(cq.Vector(0,0,1), 120)
        # The third hole is not necessary as it will be created when the second hole is rotated
        # Rotate the coil
        coil = coil.rotate(cq.Vector(0,0,1), -90)
        return coil

    def export_stl(self):
        self.result.val().exportStl("CoV.stl")

if __name__ == "__main__":
    cov = CoV()