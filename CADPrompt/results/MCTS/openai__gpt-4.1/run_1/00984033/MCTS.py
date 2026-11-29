import cadquery as cq

# Plate dimensions
length = 1.5
width = 0.017559
height = 0.546823

# Hole parameters
hole_diameter = 0.301003
hole_radius = hole_diameter / 2.0
num_holes = 3
# First hole center position from left and top edges
first_hole_x = 0.446488
first_hole_y_from_top = 0.050167
# Hole spacing (center-to-center)
hole_spacing = hole_diameter + 0.050167

# The plate will be modeled with its bottom face at Z=0
# Start with the plate
plate = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(height)
)

# Calculate the Y coordinate of the top edge (since the plate is centered at (0,0))
y_top = width / 2.0
# The holes are to be positioned near the top left corner
# The X coordinate of the left edge is -length/2
# The Y coordinate of the top edge is width/2

# List to store hole center positions
hole_centers = []
for i in range(num_holes):
    x = -length/2 + first_hole_x + i * hole_spacing
    y = y_top - first_hole_y_from_top
    hole_centers.append((x, y))

# Cut the holes through the plate
plate_with_holes = (
    plate.faces('>Z')
    .workplane()
    .pushPoints(hole_centers)
    .hole(hole_diameter)
)

# Rotate the part 180 degrees around the Z axis
final_part = plate_with_holes.rotate((0,0,0), (0,0,1), 180)

# Export to STL
final_part.val().exportStl("MCTS.stl")