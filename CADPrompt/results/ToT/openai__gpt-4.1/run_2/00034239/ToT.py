import cadquery as cq

# Dimensions
length = 1.5
width = 1.2
height = 0.15
large_hole_dia = 0.675
small_hole_dia = 0.1968
edge_offset = 0.033

# Create the base rectangular prism
result = cq.Workplane('XY').box(length, width, height)

# Calculate y position for all holes (centered)
hole_y = 0

# Positions for small holes (centered along width)
left_hole_x = -length/2 + edge_offset + small_hole_dia/2
right_hole_x = length/2 - edge_offset - small_hole_dia/2

# Central hole (at origin)
result = result.faces('>Z').workplane(centerOption='CenterOfMass') \
    .hole(large_hole_dia)

# Left small hole
result = result.faces('>Z').workplane(centerOption='CenterOfMass') \
    .pushPoints([(left_hole_x, hole_y)]) \
    .hole(small_hole_dia)

# Right small hole
result = result.faces('>Z').workplane(centerOption='CenterOfMass') \
    .pushPoints([(right_hole_x, hole_y)]) \
    .hole(small_hole_dia)

# Export to STL
result.val().exportStl("ToT.stl")