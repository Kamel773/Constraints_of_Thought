import cadquery as cq
length = 1.16102
width = 0.0729
height = 1.5
d_hole = 0.072899
left_offset = 0.252909
right_offset = 0.127776
top_offset = 0.595655
x_left = -length/2 + left_offset
x_right = length/2 - right_offset
y_hole = 0
top_face_z = height/2
z_hole = top_face_z - top_offset
result = cq.Workplane('XY').box(length, width, height)
result = result.faces('>Z').workplane(origin=(0,0,z_hole), centerOption="CenterOfMass").pushPoints([(x_left, y_hole), (x_right, y_hole)]).hole(d_hole, height)
result.val().exportStl("MCTS_with_Const.stl")