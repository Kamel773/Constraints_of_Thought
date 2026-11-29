import cadquery as cq
length = 1.5
width = 0.016304
height = 1.22283
hole_dia = 0.130435
holes_count = 3
hole_spacing = 0.195652
first_hole_offset = 0.433378
result = cq.Workplane("XY").box(length, width, height, centered=(True, True, True))
hole_centers_z = []
first_center_z = -height/2 + first_hole_offset
for i in range(holes_count):
    hole_centers_z.append(first_center_z + i * hole_spacing)
hole_x = -length/2 + first_hole_offset
hole_y = 0
for zc in hole_centers_z:
    result = result.faces("<Z").workplane(centerOption="CenterOfMass").center(hole_x, hole_y).hole(hole_dia)
result.val().exportStl("MCTS_with_Const.stl")