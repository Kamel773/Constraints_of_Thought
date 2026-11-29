import cadquery as cq

# Dimensions
main_length = 1.05
main_width = 0.375
main_height = 0.9

groove_length = 0.6
# Groove rectangle width = 0.15 in the Y direction (height in YZ plane)
groove_width = 0.15
groove_height = main_height  # 0.9

# Create the main rectangle (base block)
main_block = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Calculate groove centers (in YZ plane, attached to left and right faces)
x_left = -main_length/2  # left face X coordinate
x_right = main_length/2  # right face X coordinate

y_center = 0.0
z_center = main_height/2

groove1 = (
    cq.Workplane("YZ")
    .workplane(offset=x_left)
    .center(z_center, y_center)  # Move to match the center of the left face
    .rect(groove_length, groove_width)
    .extrude(-main_width/2 - groove_length/2)  # Extrude negative X (outwards)
)

# For groove2, extrude +X (outwards from right face)
groove2 = (
    cq.Workplane("YZ")
    .workplane(offset=x_right)
    .center(z_center, y_center)
    .rect(groove_length, groove_width)
    .extrude(main_width/2 + groove_length/2)
)

# Combine all parts
result = main_block.union(groove1).union(groove2)

# Export as STL
result.val().exportStl("Const.stl")