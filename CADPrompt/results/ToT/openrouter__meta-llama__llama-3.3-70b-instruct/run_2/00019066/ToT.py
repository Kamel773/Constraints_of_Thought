from cadquery import cq

# Create a rectangle
rect = cq.Workplane("XY").rect(0.345, 0.0024).extrude(0.0024)

# Add a small rectangular rod at one corner of the rectangle
rod = rect.faces("<Z").workplane().rect(0.00375, 0.75).extrude(0.0075)

# Combine the rectangle and the rod
result = rect.union(rod)

# Export the result to an STL file
result.val().exportStl("ToT.stl")