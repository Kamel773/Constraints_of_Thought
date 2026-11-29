import cadquery as cq

length = 1.5
width = 0.017559
height = 0.546823
hole_dia = 0.301003
num_holes = 3
hole_spacing = hole_dia + 0.050167
first_hole_x = 0.446488
first_hole_y = 0.050167

plate = cq.Workplane('XY').box(length, width, height)

z_top = height / 2
hole_z = z_top - first_hole_y
hole_x_positions = [first_hole_x + i * hole_spacing - length / 2 for i in range(num_holes)]

hole_centers = [(x, 0, hole_z - height / 2) for x in hole_x_positions]

result = plate
for x in hole_x_positions:
    result = result.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([(x, 0)]).hole(hole_dia)

result = result.rotate((0,0,0), (0,0,1), 180)

result.val().exportStl("MCTS_with_Const.stl")
