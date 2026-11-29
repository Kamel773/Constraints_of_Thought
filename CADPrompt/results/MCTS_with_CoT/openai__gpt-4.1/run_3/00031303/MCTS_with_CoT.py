import cadquery as cq

# Dimensions
rect_length = 0.75  # length of the rectangle (vertical direction)
rect_width = 0.75   # width of the rectangle (horizontal direction)
semi_diam = 0.75    # diameter of the semi-circle attached at bottom
extrude_height = 0.16071
cutout_diam = semi_diam / 4  # diameter of the circular cutout

# Start sketching on XY plane
wp = cq.Workplane('XY')

# Draw the rectangle (base at y=0, top at y=rect_length)
rect = wp.rect(rect_width, rect_length)

# The center of the semi-circle will be at (0, -semi_diam/2)
# So, move to bottom center of the rectangle (0, -rect_length/2)
# and add the semi-circle
u_shape = (
    rect
    .moveTo(0, -rect_length/2)
    .radiusArc((semi_diam/2, -rect_length/2 - semi_diam/2), semi_diam/2)
    .threePointArc((0, -rect_length/2 - semi_diam), (-semi_diam/2, -rect_length/2 - semi_diam/2))
    .close()
)

# Extrude to specified height
solid = u_shape.extrude(extrude_height)

# Circular cutout at the center of the semi-circle
cutout_center = (0, -rect_length/2 - semi_diam/2)
solid = solid.faces('>Z').workplane(centerOption='CenterOfBoundBox').center(cutout_center[0], cutout_center[1]).hole(cutout_diam, extrude_height)

solid.val().exportStl("MCTS_with_CoT.stl")