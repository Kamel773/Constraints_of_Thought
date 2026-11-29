import cadquery as cq

side_length = 0.86802
extrude_height = 0.152284

# Create a square (as a face extruded by 0)
square = cq.Workplane('XY').center(0, 0).rect(side_length, side_length, centered=True).extrude(0)

# Create the semicircle (actually a full circle for union)
circle = cq.Workplane('XY').center(0, side_length/2).circle(side_length/2).extrude(0)

# Union the two shapes (solids)
shape_2d = square.union(circle)

# Extrude the final shape
result = shape_2d.extrude(extrude_height)

# Export to STL
result.val().exportStl('CTP.stl')