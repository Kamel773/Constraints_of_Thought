import cadquery as cq

# Dimensions
dx = 1.5          # length (X)
dy = 0.016304     # width (Y)
dz = 1.22283      # height (Z)
hole_diam = 0.130435
hole_spacing = 0.195652
first_hole_x = 0.433378
num_holes = 3

# Create base box
result = cq.Workplane('XY').box(dx, dy, dz)

# Calculate Y and Z positions for holes
hole_y = 0  # centered through width (Y)
hole_z = 0  # centered through height (Z)

# The holes are aligned along the height (Z), positioned towards one side (in X)
# First hole at X = -dx/2 + first_hole_x
hole_x = -dx/2 + first_hole_x

# Calculate Z positions for each hole; holes are spaced along Z (height)
hole_centers = [(-dz/2) + (i * hole_spacing) for i in range(num_holes)]

# Drill holes
for zc in hole_centers:
    result = result.faces('>X').workplane(centerOption='CenterOfMass') \
        .center(hole_x - dx/2, hole_y) \
        .transformed(offset=(0, 0, zc)).hole(hole_diam)

# Export the STL
result.val().exportStl("CoT_RS.stl")
