import cadquery as cq
length = 1.5
width = 0.016304
height = 1.22283
hole_dia = 0.130435
hole_spacing = 0.195652
hole_count = 3
hole_x = 0.433378
hole_y = 0
hole_z_start = -(height/2) + (hole_dia/2)
holes_pos = [hole_z_start + i*hole_spacing for i in range(hole_count)]
result = cq.Workplane('XY').box(length, width, height)
for zc in holes_pos:
    result = result.faces('>Y').workplane(centerOption='CenterOfMass').pushPoints([(hole_x - length/2, zc)]).hole(hole_dia, depth=width)
result.val().exportStl("MCTS_with_Const.stl")