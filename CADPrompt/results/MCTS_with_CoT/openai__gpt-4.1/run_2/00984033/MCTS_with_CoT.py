import cadquery as cq

# Parameters
length = 1.5
width = 0.017559
height = 0.546823
hole_diam = 0.301003
n_holes = 3
first_hole_x = 0.446488
first_hole_y = 0.050167
hole_spacing = hole_diam + 0.050167

# Create base plate
plate = cq.Workplane('XY').box(length, width, height)

# Top face is at Z = height/2; center of plate is (0,0,0)
top_face_z = height / 2

# Calculate Y position of holes (relative to center)
hole_center_y = (width / 2) - first_hole_y
# X position of first hole is (left edge) - (center) + offset
hole_center_x0 = - (length / 2) + first_hole_x

# Create holes positions
hole_centers = [
    (hole_center_x0 + i * hole_spacing, hole_center_y)
    for i in range(n_holes)
]

# Cut holes
holes = plate.faces('>Z').workplane()
for x, y in hole_centers:
    holes = holes.pushPoints([(x, y)]).hole(hole_diam)

# Rotate final part 180 degrees about Z axis
final = holes.rotate((0,0,0), (0,0,1), 180)

# Export as STL
final.val().exportStl("MCTS_with_CoT.stl")