from cadquery import cq

# Create a rectangular prism base
prism_base = cq.Workplane("XY").rect(1, 0.1).extrude(1.25)

# Extrude the rectangular prism slightly
extrusion = prism_base.faces("<Z").workplane().rect(1, 0.1).extrude(0.1)

# Create a rectangular hole within the prism
hole = cq.Workplane("XY").rect(0.5, 0.1).extrude(0.075)

# Position the hole centered horizontally and near the bottom of the prism
hole = hole.translate((0.25, 0.05, 0.25))

# Cut the hole from the prism
result = extrusion.cut(hole)

# Translate the entire structure for better positioning and visualization
result = result.translate((0.5, 0.5, 0.5))

# Save the result as an STL file
result.val().exportStl("Const.stl")