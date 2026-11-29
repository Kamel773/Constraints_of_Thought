from cadquery import cq

# Create a rectangular prism
result = cq.Workplane("XY").rect(1, 0.1).extrude(1.25)

# Extrude the rectangle slightly
result = result.faces("+Z").fillet(0.01)

# Create a rectangular hole
hole = cq.Workplane("XY").rect(0.5, 0.1).extrude(0.075)

# Position the hole centered horizontally and close to the bottom of the prism
result = result.cut(hole.translate((0.25, 0, 0.25)))

# Translate the entire structure for better positioning and visualization
result = result.translate((0.5, 0, 0))

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")