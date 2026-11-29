from cadquery import cq

# Create a ring with the specified dimensions
ring = (cq.Workplane("XY").circle(0.75, forConstruction=True)
                   .circle(0.72616).extrude(0.01463)
                   ).val().exportStl("ToT.stl")