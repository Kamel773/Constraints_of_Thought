import cadquery as cq

# Parameters
total_length = 1.5
width = 0.016304
height = 1.22283
hole_dia = 0.130435
num_holes = 3
hole_spacing = 0.195652
first_hole_offset = 0.433378

# Create the base box
result = cq.Workplane('XY').box(total_length, width, height, centered=(True, True, True))

# Calculate hole positions (along Y axis, since height is along Z)
hole_centers = []
for i in range(num_holes):
    # The base is centered at (0,0,0), so we need to convert offsets
    # Place holes along Z (height) direction, at left edge (along X)
    x_pos = -total_length/2 + first_hole_offset
    y_pos = 0  # Centered through width
    z_pos = -height/2 + (hole_dia/2) + i*hole_spacing
    # But to ensure holes are 'aligned along height', we space along Z
    z_pos = -height/2 + first_hole_offset + i*hole_spacing
    hole_centers.append((x_pos, y_pos, z_pos))

# Actually, per the prompt, the holes should start first_hole_offset from left edge (along X), and be spaced along Z (height)
# So, we need to fix positions:
# x_pos = -total_length/2 + first_hole_offset
# y_pos = 0
# z_pos = -height/2 + i*hole_spacing

hole_x = -total_length/2 + first_hole_offset
hole_y = 0  # centered through width

# Drill the holes
for i in range(num_holes):
    hole_z = -height/2 + i*hole_spacing  # spacing along Z (height)
    result = result.faces('>X').workplane(centerOption='CenterOfMass') \
        .transformed(offset=(hole_x + total_length/2, hole_y, hole_z)) \
        .hole(hole_dia)

# Save as STL
result.val().exportStl("CoT.stl")
