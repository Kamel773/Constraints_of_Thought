from cadquery import cq

diameter = 0.419231
height = 0.75
radius = diameter / 2

# Create a sketch of two overlapping circles
result = (cq.Workplane("XY")
           .circle(radius).circle(radius).translate((0.175, 0, 0))
           .extrude(height)
           .translate((-0.09259, -0.022198, height/2))
           )

# Create the second cylinder
result2 = (cq.Workplane("XY")
           .circle(radius).circle(radius).translate((0.175, 0, 0))
           .extrude(height)
           .translate((0.082574, 0.01872, height/2))
           )

# Combine the two cylinders
final_result = result.union(result2)

# Save the output as an STL file
final_result.val().exportStl("ToT.stl")