from cadquery import cq

cq = cq
# Create a new CADQuery assembly
result = (cq.Workplane("XY")
           # Create a cylinder with a height of 0.09494 units and an outer diameter of 1.5 units
           .circle(0.75).extrude(0.09494)
           # Create a central hole through the cylinder with a diameter of 0.93038 units and the same height as the cylinder
           .faces("<Z")
           .hole(0.46519, 0.09494))

# Export the result as an STL file
result.val().exportStl("ToT.stl")