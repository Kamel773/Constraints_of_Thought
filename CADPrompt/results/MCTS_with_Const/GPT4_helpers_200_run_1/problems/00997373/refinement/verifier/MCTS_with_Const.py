import cadquery as cq

# Dimensions
length = 1.5
width = 0.016304
height = 1.22283
hole_diameter = 0.130435
hole_radius = hole_diameter / 2
hole_spacing = 0.195652
first_hole_offset = 0.433378
num_holes = 3

# Create base solid (centered at origin)
result = cq.Workplane('XY').box(length, width, height, centered=(True, True, True))

# Holes: aligned along X (height direction), spaced by hole_spacing, starting first_hole_offset from left edge
hole_centers = []
for i in range(num_holes):
    # X: start from -length/2 (left edge), add offset and spacing
    x = -length/2 + first_hole_offset + i*hole_spacing
    # Y: holes centered across width
    y = 0
    # Z: centered in height (along Z)
    z = 0
    hole_centers.append((x, y, z))

# Drill through holes along Y (width), centered through the width
for x, y, z in hole_centers:
    result = result.faces('>Y').workplane(origin=(x, width/2, z)).hole(hole_diameter, width + 0.01)

result.val().exportStl("MCTS_with_Const.stl")
