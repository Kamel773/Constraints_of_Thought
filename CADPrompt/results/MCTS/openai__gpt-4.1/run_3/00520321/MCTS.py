import cadquery as cq

# Dimensions
length = 1.23418
width = 0.617188
height = 0.75
cyl_dia = 0.380469
cyl_height = 0.140625
edge_padding = 0.118359

# Create the base block
lego = cq.Workplane("XY").box(length, width, height)

# Calculate cylinder positions along X (length)
cyl_center_offset_x = edge_padding + cyl_dia / 2
# The two cylinders are symmetrically placed from each end
cyl_positions_x = [
    - (length/2) + cyl_center_offset_x,
    (length/2) - cyl_center_offset_x
]
# Both cylinders are centered along Y
cyl_center_y = 0

# Place cylinders on the bottom face (Z = -height/2)
lego = (
    lego.faces("<Z")
        .workplane(centerOption="CenterOfMass")
        .pushPoints([(x, cyl_center_y) for x in cyl_positions_x])
        .circle(cyl_dia/2)
        .extrude(cyl_height)
)

# Export the result
lego.val().exportStl("MCTS.stl")