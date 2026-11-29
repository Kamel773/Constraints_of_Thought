import cadquery as cq

# Parameters
dim_length = 1.5            # X (length)
dim_width = 0.016304        # Y (width)
dim_height = 1.22283        # Z (height)
hole_diameter = 0.130435
hole_radius = hole_diameter / 2
num_holes = 3
hole_spacing = 0.195652     # Distance between centers
hole_offset_from_left = 0.433378

# Create the base box
town = (
    cq.Workplane("XY")
    .rect(dim_length, dim_height)
    .extrude(dim_width)
)

# Calculate the Y position for the holes (centered through width)
hole_center_y = dim_width / 2

# Calculate the X position for the holes (fixed offset from left edge)
hole_center_x = -dim_length / 2 + hole_offset_from_left

# Calculate the Z positions for each of the three holes (even spacing)
hole_centers_z = [
    -dim_height / 2 + (hole_radius) + i * hole_spacing
    for i in range(num_holes)
]

# Actually, based on the description, the first hole's center is at a fixed offset, and the rest are spaced upwards:
hole_centers_z = [
    -dim_height / 2 + hole_offset_from_left + i * hole_spacing
    for i in range(num_holes)
]
# But the description says 'from the left edge' for X, so the Z positions should be spaced along height, but the offset is from left in X. So fix:
hole_center_x = -dim_length / 2 + hole_offset_from_left
hole_centers_z = [
    -dim_height / 2 + (hole_radius) + i * hole_spacing for i in range(num_holes)
]

# Cut the holes (through all width)
for z in hole_centers_z:
    town = (
        town.faces(">Y")
        .workplane(centerOption="CenterOfMass")
        .center(hole_center_x, z)
        .hole(hole_diameter, depth=dim_width)
    )

# Export as STL
town.val().exportStl("MCTS.stl")