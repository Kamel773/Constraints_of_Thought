import cadquery as cq

# Dimensions
length = 1.5
width = 1.2
height = 0.15
large_hole_dia = 0.675
small_hole_dia = 0.1968
edge_offset = 0.033

# Create base rectangle
result = cq.Workplane("XY").box(length, width, height)

# Central hole (at origin)
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox') \
    .hole(large_hole_dia)

# Y coordinate for all holes
hole_y = 0

# X positions for two small holes (left and right)
hole_x_left = -(length/2 - edge_offset - small_hole_dia/2)
hole_x_right = (length/2 - edge_offset - small_hole_dia/2)

# Drill left hole
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox') \
    .pushPoints([(hole_x_left, hole_y), (hole_x_right, hole_y)]) \
    .hole(small_hole_dia)

# Export as STL
result.val().exportStl("ToT.stl")