import cadquery as cq

length = 1.5
width = 1.2
height = 0.15
large_hole_dia = 0.675
small_hole_dia = 0.1968
edge_offset = 0.033

result = cq.Workplane('XY').box(length, width, height)

# Central large hole
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(large_hole_dia)

# Small hole positions
x_left = -length/2 + edge_offset + small_hole_dia/2
x_right = length/2 - edge_offset - small_hole_dia/2
y_pos = 0

# Drill both small holes
result = result.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([
    (x_left, y_pos),
    (x_right, y_pos)
]).hole(small_hole_dia)

result.val().exportStl("MCTS_with_Const.stl")
