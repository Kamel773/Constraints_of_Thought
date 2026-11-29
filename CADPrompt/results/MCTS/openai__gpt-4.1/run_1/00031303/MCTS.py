import cadquery as cq

# Dimensions
rect_length = 0.75   # along Y (vertical)
rect_width = 0.75    # along X (horizontal)
semi_diameter = 0.75 # diameter of semi-circle (matches rect width)
extrude_height = 0.16071
hole_diameter = semi_diameter / 4  # 0.1875
hole_diameter = 0.267857  # As per problem statement

# Start a 2D sketch
result = (
    cq.Workplane("XY")
    # Draw rectangle, bottom-left at (-(rect_width/2), 0), top-right at (rect_width/2, rect_length)
    .rect(rect_width, rect_length)
    # Move to center of bottom edge
    .moveTo(0, -rect_length/2)
    # Draw a semi-circle (arc of 180 deg) attached to the bottom edge
    .threePointArc((semi_diameter/2, -rect_length/2), (0, -rect_length/2 - semi_diameter/2))
    .threePointArc((-semi_diameter/2, -rect_length/2), (0, -rect_length/2))
    .close()
    # Extrude the combined profile
    .extrude(extrude_height)
)

# Cut a circular hole at the center of the semi-circle (bottom center)
result = (
    result.faces("<Z").workplane(centerOption='CenterOfMass')
    .transformed(offset=(0, -rect_length/2 - semi_diameter/2, extrude_height/2))
    .hole(hole_diameter, depth=extrude_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")