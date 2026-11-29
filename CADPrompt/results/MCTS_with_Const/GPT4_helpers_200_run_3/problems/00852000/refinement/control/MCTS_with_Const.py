import cadquery as cq

length = 0.830095
width = 0.830095
height = 0.1703531

pocket_length = 0.676879
pocket_width = 0.676879
pocket_depth = 0.105467

bottom_circ_dia = 0.327945
bottom_circ_height = 0.105467

corner_circ_dia = 0.25606
corner_circ_height = 0.094448

# Main body
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Cut the pocket on the top
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(pocket_length, pocket_width)
    .cutBlind(-pocket_depth)
)

# Add bottom round boss
result = (
    result.faces("-Z")
    .workplane(centerOption="CenterOfMass")
    .circle(bottom_circ_dia / 2)
    .extrude(bottom_circ_height)
)

# Add corner cylinders on the largest +Z face
z_faces = result.faces("+Z").vals()
largest_face = max(z_faces, key=lambda f: f.Area())
wp = cq.Workplane(obj=largest_face).workplane(centerOption="CenterOfMass")
corner_offset = (length / 2) - (corner_circ_dia / 2) - 1e-6
corner_positions = [
    ( corner_offset,  corner_offset),
    (-corner_offset,  corner_offset),
    (-corner_offset, -corner_offset),
    ( corner_offset, -corner_offset)
]
for x, y in corner_positions:
    wp = wp.pushPoints([(x, y)]).circle(corner_circ_dia / 2).extrude(corner_circ_height)
# Combine the corner cylinders with the main body
result = result.union(wp)

result.val().exportStl("MCTS_with_Const.stl")
