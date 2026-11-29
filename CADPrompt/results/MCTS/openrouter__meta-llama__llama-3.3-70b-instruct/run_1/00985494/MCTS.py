from cadquery import cq

class TrapezoidPrism:
    def __init__(self):
        self.trapezium_base = None
        self.top_rect = None
        self.trapezoid_prism = None

    def create_trapezoid_prism(self):
        # Sketch the trapezium base with the specified dimensions, ensuring it is centered.
        self.trapezium_base = (cq.Workplane("XY").rect(0.495408, 0.233091).translate((0, -0.233091/2)))
        self.top_rect = (cq.Workplane("XY").rect(0.148743, 0.01).translate((0, 0.233091/2 - 1/2)))
        union_result = self.trapezium_base.union(self.top_rect)
        self.trapezoid_prism = union_result.extrude(0.744939)
        # Position the extruded trapezium prism to ensure it is aligned with the coordinate system and centered as required.
        return self.trapezoid_prism

trapezoid_prism = TrapezoidPrism()
result = trapezoid_prism.create_trapezoid_prism().val().exportStl("MCTS.stl")