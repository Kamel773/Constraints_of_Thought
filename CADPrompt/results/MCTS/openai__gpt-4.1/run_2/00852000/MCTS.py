import cadquery as cq

# Parameters
square_len = 0.830095
square_wid = 0.830095
square_height = 0.1703531
inner_square_len = 0.676879
inner_square_wid = 0.676879
inner_square_depth = 0.105467
bottom_circle_diam = 0.327945
bottom_circle_height = 0.105467
corner_circle_diam = 0.25606
corner_circle_height = 0.094448

# Main square base
result = (
    cq.Workplane("XY")
    .rect(square_len, square_wid)
    .extrude(square_height)
)

# Hollow out the inside with a centered square pocket from the top face (cut, don't remove the top)
# Select only the top face (largest face normal +Z)
result = (
    result.faces("<Z")  # Fix: use <Z to select the largest area +Z face
    .workplane(centerOption="CenterOfBoundBox")
    .rect(inner_square_len, inner_square_wid)
    .cutBlind(-inner_square_depth)
)

# Add small circle at the center of the bottom face
result = (
    result.faces("<Z")  # Fix: use <Z to select the largest area -Z face
    .workplane(centerOption="CenterOfBoundBox")
    .circle(bottom_circle_diam/2)
    .extrude(bottom_circle_height)
)

# Add four smaller circles (posts) on top corners
corner_offset = (square_len/2 - corner_circle_diam/2 - 0.03, square_wid/2 - corner_circle_diam/2 - 0.03)
# The offset pads the circles slightly in from the very edge
# Adjust the 0.03 if a tighter corner is needed
positions = [
    ( corner_offset[0],  corner_offset[1]),
    ( corner_offset[0], -corner_offset[1]),
    (-corner_offset[0],  corner_offset[1]),
    (-corner_offset[0], -corner_offset[1])
]

for x, y in positions:
    result = (
        result.faces("<Z")
        .workplane(centerOption="CenterOfBoundBox")
        .transformed(offset=(x, y, 0))
        .circle(corner_circle_diam/2)
        .extrude(corner_circle_height)
    )

# Export to STL
result.val().exportStl("MCTS.stl")