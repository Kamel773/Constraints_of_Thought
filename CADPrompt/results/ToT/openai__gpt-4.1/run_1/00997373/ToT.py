import cadquery as cq

# Rectangle dimensions
length = 1.5          # X
width = 0.016304      # Y
height = 1.22283      # Z

# Hole specs
hole_diameter = 0.130435
hole_spacing = 0.195652
first_hole_offset = 0.433378
num_holes = 3

# The block
block = cq.Workplane('XY').box(length, width, height)

# Calculate the hole positions
hole_x = -length/2 + first_hole_offset  # From left edge
hole_y = 0  # Centered through width
# Holes are aligned along Z (height), so calculate their Z positions
first_hole_z = -height/2 + hole_diameter/2  # Start near bottom, but you can adjust if needed
hole_centers_z = [
    -height/2 + (first_hole_offset) + i*hole_spacing
    for i in range(num_holes)
]

# But based on description: the holes are aligned "along the height", the offset (0.433378) is from the left edge (X), and the centers are separated by 0.195652 units ALONG the height, so along Z.

# So holes are at (X=hole_x, Y=0 (centered), Z= z positions)
hole_centers_z = [
    -height/2 + first_hole_offset + i*hole_spacing
    for i in range(num_holes)
]

result = block
for zc in hole_centers_z:
    result = result.faces('>Y').workplane(centerOption='CenterOfMass').center(hole_x, zc).hole(hole_diameter)

result.val().exportStl("ToT.stl")