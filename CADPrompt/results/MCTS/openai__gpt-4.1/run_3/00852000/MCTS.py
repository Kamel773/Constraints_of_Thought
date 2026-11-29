import cadquery as cq

# Parameters
square_size = 0.830095
square_height = 0.1703531
inner_square_size = 0.676879
inner_cut_depth = 0.105467
bottom_circle_diameter = 0.327945
bottom_circle_height = inner_cut_depth
corner_circle_diameter = 0.25606
corner_circle_height = 0.094448

# 1. Sketch base square and extrude
result = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(square_height)
)

# 2. Cut centered inner square from the top face (hollow out)
result = (
    result.faces("+Z")[0]
    .workplane(centerOption="CenterOfBoundBox")
    .rect(inner_square_size, inner_square_size)
    .cutBlind(-inner_cut_depth)
)

# 3. Create bottom-centered circle and extrude up
result = (
    result.faces("-Z")[0]
    .workplane(centerOption="CenterOfBoundBox")
    .circle(bottom_circle_diameter / 2)
    .extrude(bottom_circle_height)
)

# 4. Create 4 corner circles on the top face, extrude up
# Calculate offset for corner circles (distance from center to center of circle)
corner_offset = (square_size / 2) - (corner_circle_diameter / 2) * 1.1  # small offset from the very edge
corner_positions = [
    ( corner_offset,  corner_offset),
    (-corner_offset,  corner_offset),
    (-corner_offset, -corner_offset),
    ( corner_offset, -corner_offset)
]

# Select only the top-most face (avoid ValueError)
wp = result.faces("+Z")[0].workplane(centerOption="CenterOfBoundBox")
wp = wp.pushPoints(corner_positions).circle(corner_circle_diameter / 2)
result = wp.extrude(corner_circle_height)

# Export as STL
result.val().exportStl("MCTS.stl")