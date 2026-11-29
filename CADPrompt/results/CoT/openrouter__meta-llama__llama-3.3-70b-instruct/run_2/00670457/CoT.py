from cadquery import cq

# Create a sketch of a long rectangle
rect = (cq.Workplane("XY")
       .rect(0.051687, 0.120604))

# Create a sketch of an isosceles trapezium
trap = (cq.Workplane("XY")
       .moveTo(0, 0.120604/2)
       .lineTo(0.051687/2, 0.120604/2 + 0.01)
       .lineTo(0.051687/2, -0.120604/2 + 0.01)
       .lineTo(0, -0.120604/2)
       .close())

# Extrude the shapes to a height of 0.75 units
rect = rect.extrude(0.75)
trap = trap.extrude(0.75)

# Combine the rectangle and trapezium
combined = rect.union(trap)

# Save the result as an STL file
combined.val().exportStl("CoT.stl")