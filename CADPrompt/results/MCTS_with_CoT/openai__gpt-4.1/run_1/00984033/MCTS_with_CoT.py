import cadquery as cq
length = 1.5
width = 0.017559
height = 0.546823
hole_dia = 0.301003
hole_spacing = hole_dia + 0.050167
first_hole_x = 0.446488
first_hole_y = 0.050167
wp = cq.Workplane('XY')
plate = wp.rect(length, width).extrude(height)
hole_centers = []
for i in range(3):
    x = -length/2 + first_hole_x + i * hole_spacing
    y = width/2 - first_hole_y
    hole_centers.append((x, y))
plate = plate.faces('>Z').workplane().pushPoints(hole_centers).hole(hole_dia)
plate = plate.rotate((0,0,0), (0,0,1), 180)
plate.val().exportStl("MCTS_with_CoT.stl")