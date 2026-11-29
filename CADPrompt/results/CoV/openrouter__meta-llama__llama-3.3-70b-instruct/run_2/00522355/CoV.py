import cadquery as cq

class CoV:
    def __init__(self):
        self.outer_radius = 0.266827
        self.inner_radius = 0.249519
        self.height = 0.75
        self.tiny_hole_radius = 0.045072
        self.tiny_hole_depth = 0.034616
        self.create_model()
        self.export_model()

    def create_model(self):
        # Create outer cylinder
        self.outer_cylinder = cq.Workplane('XY').circle(self.outer_radius).extrude(self.height)

        # Create inner cylinder
        self.inner_cylinder = cq.Workplane('XY').circle(self.inner_radius).extrude(self.height)

        # Create hollow cylinder by cutting out the inner cylinder from the outer cylinder
        self.hollow_cylinder = self.outer_cylinder.cut(self.inner_cylinder)

        # Create a workplane at the bottom of the hollow cylinder
        self.bottom_circle = self.hollow_cylinder.faces('<Z').val()

        # Create a tiny hole at the center of the bottom circle
        self.tiny_hollow_circle = cq.Workplane('XY').circle(self.tiny_hole_radius).extrude(-self.tiny_hole_depth)

        # Combine the hollow cylinder and the tiny hole
        self.result = self.hollow_cylinder.cut(self.tiny_hollow_circle)

    def export_model(self):
        # Export the result as an STL file
        self.result.val().exportStl("CoV.stl")

# Create an instance of the CoV class
coop = CoV()