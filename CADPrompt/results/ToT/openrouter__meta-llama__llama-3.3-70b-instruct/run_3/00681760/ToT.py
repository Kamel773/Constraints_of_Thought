from cadquery import cq

# Create a rectangle
rect = cq.Workplane("XY").rect(0.525, 0.75, centered=True).extrude(0.1125)

# Create a sketch of an isosceles trapezium
trap = (cq.Workplane("XY")
       .moveTo(-0.2625 + 0.1125, 0.1125/2)
       .lineTo(0.2625 - 0.1125, 0.1125/2)
       .lineTo(0.2625 - 0.1125, -0.1125/2)
       .lineTo(-0.2625 + 0.1125, -0.1125/2)
       .close()
       .extrude(0.75))

# Attach the smaller base of the trapezium to one of the longer edges of the rectangle
assembly = rect.union(trap)

# Save the output as an STL file
assembly.val().exportStl("ToT.stl")