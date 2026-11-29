import cadquery as cq

# Dimensions
length = 1.5
width = 1.2
height = 0.15
large_hole_dia = 0.675
small_hole_dia = 0.1968
edge_offset = 0.033

# Create base solid
result = cq.Workplane('XY').box(length, width, height)

# Center plane Z
z_plane = -height/2

# Create large central hole
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(large_hole_dia)

# Compute small hole X positions
x_left = -length/2 + edge_offset + small_hole_dia/2
x_right = length/2 - edge_offset - small_hole_dia/2

# Y position (centered)
y_pos = 0

# Drill left small hole
result = result.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([(x_left, y_pos)]).hole(small_hole_dia)

# Drill right small hole
result = result.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([(x_right, y_pos)]).hole(small_hole_dia)

# Export to STL
result.val().exportStl("MCTS_with_Const.stl")