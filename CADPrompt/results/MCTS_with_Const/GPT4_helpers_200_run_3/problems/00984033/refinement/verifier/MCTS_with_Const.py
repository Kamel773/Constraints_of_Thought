import cadquery as cq
length = 1.5
width = 0.017559
height = 0.546823
hole_dia = 0.301003
hole_radius = hole_dia / 2
first_hole_x = 0.446488
first_hole_y = 0.050167
hole_spacing = hole_dia + 0.050167
# Create the plate
plate = cq.Workplane('XY').box(length, width, height)
# Calculate hole centers in XY plane (on the top face)
hole_centers = []
for i in range(3):
    cx = -length/2 + first_hole_x + i * hole_spacing
    cy = 0  # Centered along width
    hole_centers.append((cx, cy))
# Cut holes from the top face
result = plate.faces('>Z').workplane(origin=(0,0,height/2 - first_hole_y)).pushPoints(hole_centers).hole(hole_dia)
# Rotate 180 deg around Z axis
result = result.rotate((0,0,0), (0,0,1), 180)
result.val().exportStl("MCTS_with_Const.stl")
