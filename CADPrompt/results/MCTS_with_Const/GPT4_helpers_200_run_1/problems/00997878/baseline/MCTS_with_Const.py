import cadquery as cq

# Dimensions
block_length = 0.448905
block_width = 0.75
block_height = 0.136861
hole_length = 0.328467
hole_width = 0.229927
hole_spacing = 0.104015
hole_corner_radius = min(hole_length, hole_width) * 0.13  # Reasonable corner fillet

# Base solid block
result = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

# Calculate hole center positions
hole_center_y = 0  # Centered vertically
hole_centers_x = [
    - (hole_spacing + hole_length) / 2,
    (hole_spacing + hole_length) / 2
]

# Cut two holes with rounded corners
for cx in hole_centers_x:
    result = (
        result.faces(">Z")
        .workplane(centerOption="CenterOfMass")
        .center(cx, hole_center_y)
        .rect(hole_length, hole_width, forConstruction=False)
        .extrude(-block_height, combine=True)
        .edges("<Z")
        .fillet(hole_corner_radius)
    )

result.val().exportStl("MCTS_with_Const.stl")
