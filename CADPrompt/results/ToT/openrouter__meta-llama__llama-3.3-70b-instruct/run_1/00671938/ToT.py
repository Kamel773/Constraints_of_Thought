from cadquery import cq

diameter = 0.419231
height = 0.75
radius = diameter / 2

# Create a sketch with two overlapping circles
result = (cq.Workplane("XY")
          .circle(radius).circle(radius).extrude(height)
           )

# Position the first cylinder
cylinder1 = result.translate((-.09259, -.022198, height/2))

# Position the second cylinder
cylinder2 = result.translate((.082574,.01872, height/2))

# Combine the two cylinders into one object
combined = cylinder1.union(cylinder2)

# Export the combined object to STL
combined.val().exportStl("ToT.stl")