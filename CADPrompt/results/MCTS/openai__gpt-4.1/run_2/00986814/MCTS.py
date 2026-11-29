import cadquery as cq

# Parameters
rect_length = 0.25  # X direction
rect_width = 0.75   # Y direction
rect_height = 0.02  # Z direction
cyl_diameter = 0.07
cyl_radius = cyl_diameter / 2
cyl_height = 0.04

# Base rectangle
result = (
    cq.Workplane('XY')
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Placement of the two cylinders on one end (shorter side)
# Place them on the top face, at one end of the rectangle (let's choose the -rect_length/2 edge),
# and position them side by side along the Y axis, centered with respect to the width.
# Let's keep a small gap between the cylinders and from the edge (e.g., 0.015 units from the X edge, and 0.01 units between cylinders)
cyl_edge_offset = 0.015
cyl_gap = 0.01

# Compute Y positions so they're side by side, centered on width
cyl1_y = -(cyl_radius + cyl_gap/2)
cyl2_y = (cyl_radius + cyl_gap/2)

# X position (on one end)
cyl_x = -rect_length/2 + cyl_edge_offset + cyl_radius
# Z position: on top of the base
cyl_z = rect_height

# Add first cylinder
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(cyl_x, cyl1_y)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Add second cylinder
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(cyl_x, cyl2_y)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Export to STL
result.val().exportStl("MCTS.stl")