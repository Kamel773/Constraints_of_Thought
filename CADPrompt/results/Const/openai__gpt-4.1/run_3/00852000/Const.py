import cadquery as cq

# Parameters
base_length = 0.830095
base_width = 0.830095
base_height = 0.1703531

hollow_length = 0.676879
hollow_width = 0.676879
hollow_depth = 0.105467

center_cyl_dia = 0.327945
center_cyl_height = 0.105467

corner_cyl_dia = 0.25606
corner_cyl_height = 0.094448

# Create the square base
base = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

# Hollow out the inside by cutting a centered smaller square from the top to partial depth
hollow = (
    cq.Workplane("XY")
    .rect(hollow_length, hollow_width)
    .extrude(hollow_depth)
)
solid = base.cut(hollow)

# Add a small cylinder at the center of the bottom face
center_cyl = (
    cq.Workplane("XY")
    .circle(center_cyl_dia / 2)
    .extrude(center_cyl_height)
)
solid = solid.union(center_cyl)

# Calculate positions for the four corner cylinders on the top face
corner_offset_x = (base_length / 2) - (corner_cyl_dia / 2) - 0.05 * base_length
corner_offset_y = (base_width / 2) - (corner_cyl_dia / 2) - 0.05 * base_width

corner_centers = [
    ( corner_offset_x,  corner_offset_y),
    (-corner_offset_x,  corner_offset_y),
    (-corner_offset_x, -corner_offset_y),
    ( corner_offset_x, -corner_offset_y),
]

# Add corner cylinders on the top face
for (cx, cy) in corner_centers:
    cyl = (
        cq.Workplane("XY")
        .workplane(offset=base_height)
        .center(cx, cy)
        .circle(corner_cyl_dia / 2)
        .extrude(corner_cyl_height)
    )
    solid = solid.union(cyl)

# Export as STL
solid.val().exportStl("Const.stl")