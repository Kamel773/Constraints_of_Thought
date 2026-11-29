from cadquery import cq

# Create a rectangular prism
result = (cq.Workplane("XY").rect(1, 0.1).extrude(1.25))

# Extrude the rectangle slightly
result = result.faces("Z").extrude(0.01)

# Create a rectangular hole within the prism
hole = (cq.Workplane("XY", (0.25, 0, 0.25)).rect(0.5, 0.1).extrude(0.075))

# Position the hole so that it is centered horizontally and placed close to the bottom of the prism
result = result.cut(hole)

# Translate the entire structure for better positioning and visualization
result = result.translate((0.5, 0, 0))

# Save the output as an STL file
result.val().exportStl("CoT_RS.stl")