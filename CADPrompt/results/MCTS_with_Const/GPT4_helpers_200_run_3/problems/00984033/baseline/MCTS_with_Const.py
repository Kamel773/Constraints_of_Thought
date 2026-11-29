import cadquery as cq
length = 1.5
width = 0.017559
height = 0.546823
hole_dia = 0.301003
hole_radius = hole_dia / 2
first_hole_x = 0.446488
first_hole_y = 0.050167
hole_spacing = hole_dia + 0.050167
plate = cq.Workplane('XY').box(length, width, height)
top_left_x = -length / 2
front_y = -width / 2
hole_centers = []
for i in range(3):
    cx = top_left_x + first_hole_x + i * hole_spacing
    cy = front_y + width / 2
    cz = height / 2 - first_hole_y
    hole_centers.append((cx, cy, cz))
result = plate.faces('>Z').workplane(centerOption="CenterOfMass").pushPoints([(c[0], c[1]) for c in hole_centers]).hole(hole_dia)
result = result.rotate((0,0,0), (0,0,1), 180)
result.val().exportStl("MCTS_with_Const.stl")