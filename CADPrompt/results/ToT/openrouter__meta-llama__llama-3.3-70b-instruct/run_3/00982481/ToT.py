from cadquery import cq

# Create a cylinder with a height of 0.681818 units and a diameter of 0.681818 units
result = (cq.Workplane("XY")
           .circle(0.340909)
           .extrude(0.681818)
           )

# Create a circle with a diameter larger than the cylinder's, specifically 1.5 units
result = (result
           .workplane(offset=0.681818 - 0.252273)
           .circle(0.75)
           .extrude(0.252273)
           )

# Save the output with .val().exportStl("ToT.stl")
result.val().exportStl("ToT.stl")