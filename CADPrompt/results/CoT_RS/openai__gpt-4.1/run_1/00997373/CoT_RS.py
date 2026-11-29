import cadquery as cq

# Dimensions
length = 1.5
width = 0.016304
height = 1.22283
hole_diameter = 0.130435
num_holes = 3
hole_spacing = 0.195652
first_hole_offset = 0.433378

# Create the rectangular block
block = cq.Workplane("XY").box(length, width, height, centered=(True, True, True))

# Calculate X and Y positions for holes
# X: holes are centered along width (Y axis)
hole_y = 0  # centered
# Z: holes aligned along height, positioned towards one side (left edge)
# The block is centered at origin, so left edge in X is at -(length/2)
hole_x = -(length/2) + first_hole_offset
# Z positions: equally spaced along height
offset_between_holes = hole_spacing
# Center first hole along height (Z), then increase
first_hole_z = -(height/2) + hole_diameter/2  # Start near bottom, adjust if needed

# Let's place the first hole so its center is at -(height/2) + some offset, but
# since the instruction is to align "along the height" and space them by 0.195652 units,
# we start at bottom (-(height/2)) and go up each time by spacing.
hole_z_positions = [-(height/2) + hole_diameter/2 + i*hole_spacing for i in range(num_holes)]

# Drill the holes
result = block
for z in hole_z_positions:
    result = result.faces('>Y').workplane(centerOption='CenterOfMass').pushPoints([(hole_x, z)]).hole(hole_diameter)

# Export as STL
result.val().exportStl("CoT_RS.stl")