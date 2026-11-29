from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.70588, 0.40809).extrude(0.22059)

# Apply a fillet to the vertical edges
result = result.fillet(0.08)

# Center the box at the origin
result = result.translate((-(0.70588/2), -(0.40809/2), 0))

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")