import cadquery as cq

# Parameters
length = 0.75  # Top width
height = 0.340821
extrude_height = 0.031444
left_margin = 0.117823
right_margin = 0.16366
hole_offset = 0.047166

# Calculate bottom width
bottom_width = length - left_margin - right_margin  # 0.75 - 0.117823 - 0.16366

# Coordinates for the outer (base) trapezoid (centered on origin)
half_height = height / 2
# Top edge is at y = +half_height, bottom edge at y = -half_height
outer_pts = [
    (-length / 2,  half_height),  # Top left
    ( length / 2,  half_height),  # Top right
    ( bottom_width / 2, -half_height),  # Bottom right
    (-bottom_width / 2, -half_height)   # Bottom left
]

# Sketch and extrude the base trapezoid
result = (
    cq.Workplane("XY")
    .polyline(outer_pts).close()
    .extrude(extrude_height)
)

# Offset all edges inward for the inner trapezoid hole
inner_length = length - 2 * hole_offset
inner_left_margin = left_margin - hole_offset
inner_right_margin = right_margin - hole_offset
inner_bottom_width = inner_length - inner_left_margin - inner_right_margin
inner_half_height = (height - 2 * hole_offset) / 2

# Coordinates for the inner (hole) trapezoid
inner_pts = [
    (-inner_length / 2,  inner_half_height),  # Top left
    ( inner_length / 2,  inner_half_height),  # Top right
    ( inner_bottom_width / 2, -inner_half_height),  # Bottom right
    (-inner_bottom_width / 2, -inner_half_height)   # Bottom left
]

# Cut the inner trapezoidal hole
result = (
    result.faces("<Z")
    .workplane()
    .polyline(inner_pts).close()
    .cutBlind(-extrude_height)
)

result.val().exportStl("MCTS_with_CoT.stl")