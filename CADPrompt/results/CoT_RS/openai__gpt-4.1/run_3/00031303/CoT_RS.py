import cadquery as cq

# Parameters
tag_length = 0.75  # Rectangle height
rect_width = 0.75  # Rectangle width (also the diameter of the semi-circle)
semicircle_diam = 0.75
semicircle_radius = semicircle_diam / 2
extrude_height = 0.16071
cutout_diam = semicircle_diam / 4  # 0.1875
cutout_radius = cutout_diam / 2

# Start a new workplane
result = (
    cq.Workplane("XY")
    # Draw the rectangle (bottom left at (0,0) for easy positioning of semicircle)
    .rect(rect_width, tag_length)
    # Move to the bottom center of the rectangle
    .moveTo(0, -tag_length/2)
    # Draw the semi-circle
    .radiusArc((0, -tag_length/2 - semicircle_radius), semicircle_radius)
    .radiusArc((0, -tag_length/2), semicircle_radius)
    .close()
    # Extrude the profile
    .extrude(extrude_height)
)

# Cut out the hole at the center of the semi-circle (bottom center)
result = (
    result.faces("<Z").workplane(centerOption="CenterOfBoundBox")
    .center(0, -tag_length/2 - semicircle_radius)
    .hole(cutout_diam, depth=extrude_height)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")
