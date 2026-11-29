import cadquery as cq

# Dimensions
outer_len = 0.830095
outer_height = 0.1703531
inner_len = 0.676879
hollow_depth = 0.105467
bottom_cyl_dia = 0.327945
bottom_cyl_height = 0.105467
top_cyl_dia = 0.25606
top_cyl_height = 0.094448

# Start with the main square block
result = (
    cq.Workplane("XY")
    .rect(outer_len, outer_len)
    .extrude(outer_height)
)

# Hollow out the inside from the top (but not all the way through)
result = (
    result.faces("<Z")  # Use the topmost face
    .workplane(centerOption="CenterOfMass")
    .rect(inner_len, inner_len)
    .cutBlind(-hollow_depth)
)

# Add the centered bottom circle (cylinder)
result = (
    result.faces("<Z")  # Use the bottommost face (after hollow)
    .workplane(centerOption="CenterOfMass")
    .circle(bottom_cyl_dia / 2)
    .extrude(bottom_cyl_height)
)

# Add four top corner cylinders
corner_offset = (outer_len / 2) - (top_cyl_dia / 2) - 0.01
# Use '>' to ensure the topmost face is selected after any geometry changes
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([
        ( corner_offset,  corner_offset),
        (-corner_offset,  corner_offset),
        (-corner_offset, -corner_offset),
        ( corner_offset, -corner_offset)
    ])
    .circle(top_cyl_dia / 2)
    .extrude(top_cyl_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")