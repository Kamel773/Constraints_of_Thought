from cadquery import cq

# Create a sketch of a rectangle with specific dimensions.
rect = cq.Workplane("XY").rect(0.75, 0.4)

# Extrude the rectangular sketch to a specified height.
rect_extruded = rect.extrude(0.2375)

# Add a circular hole at the center of the rectangle.
hole = cq.Workplane("XY").circle(0.11875/2).extrude(0.2375)
result = rect_extruded.cut(hole)

# Export the result as an STL file.
result.val().exportStl("Const.stl")