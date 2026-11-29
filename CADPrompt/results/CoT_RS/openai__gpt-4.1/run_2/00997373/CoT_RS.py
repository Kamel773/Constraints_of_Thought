import cadquery as cq

# Dimensions
length = 1.5
width = 0.016304
height = 1.22283
hole_diameter = 0.130435
num_holes = 3
hole_spacing = 0.195652
first_hole_from_left = 0.433378

# Create the main rectangular solid
rect = cq.Workplane("XY").box(length, width, height, centered=(True, True, True))

# The holes are aligned along the height (Z), positioned toward one side (left),
# and centered through the width (Y axis)

# Calculate the X coordinate for the holes (from left edge)
left_edge_x = -length / 2
hole_x = left_edge_x + first_hole_from_left
hole_y = 0  # Centered through the width

# Calculate the Z positions for the holes
# To align the holes along the height, we start from the bottom (-height/2)
hole_z_start = -height / 2 + hole_diameter / 2  # To ensure holes are within the object
hole_zs = [hole_z_start + i * hole_spacing for i in range(num_holes)]

# Drill the holes
result = rect
for z in hole_zs:
    result = result.faces(">X").workplane(origin=(hole_x, hole_y, z)).hole(hole_diameter)

# Export to STL
result.val().exportStl("CoT_RS.stl")
