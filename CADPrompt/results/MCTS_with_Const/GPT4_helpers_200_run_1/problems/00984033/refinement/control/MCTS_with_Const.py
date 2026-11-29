import cadquery as cq

length = 1.5
width = 0.017559
height = 0.546823
hole_diameter = 0.301003
hole_radius = hole_diameter / 2
num_holes = 3
first_hole_x = 0.446488
first_hole_y = 0.050167
spacing = hole_diameter + 0.050167

# Create plate centered at origin
plate = cq.Workplane("XY").box(length, width, height)

# Calculate hole positions: relative to plate center
hole_centers = []
for i in range(num_holes):
    x = -length/2 + first_hole_x + i * spacing
    y = 0
    z = height/2 - first_hole_y
    hole_centers.append((x, y, z))

# Cut holes from the plate
result = plate
for x, y, z in hole_centers:
    result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox")\
        .transformed(offset=(x, y, 0))\
        .hole(hole_diameter, height)

# Rotate 180 degrees around Z axis
result = result.rotate((0, 0, 0), (0, 0, 1), 180)

result.val().exportStl("MCTS_with_Const.stl")
