import cadquery as cq

# Parameters
tag_length = 0.75  # length of the rectangular part
tag_width = 0.75   # width (also diameter of the semicircle)
extrude_height = 0.16071
semicircle_diameter = tag_width
semicircle_radius = semicircle_diameter / 2
cutout_diameter = semicircle_diameter / 4
cutout_radius = cutout_diameter / 2

# Start a new sketch on the XY plane
result = (
    cq.Workplane('XY')
    # Draw the rectangle (tag body), lower left at (0, semicircle_radius)
    .rect(tag_width, tag_length)
    # Position for the semicircle: center at (0, -tag_length/2)
    .moveTo(0, -tag_length/2)
    .radiusArc((semicircle_radius, -tag_length/2), semicircle_radius)
    .radiusArc((0, -tag_length/2 - semicircle_radius), semicircle_radius)
    .radiusArc((-semicircle_radius, -tag_length/2), semicircle_radius)
    .close()
    # Extrude the profile
    .extrude(extrude_height)
)

# Position of the cutout: center of semicircle
cutout_center = (0, -tag_length/2 - semicircle_radius)

# Add the circular cutout
result = (
    result.faces('>Z')
    .workplane(origin=(cutout_center[0], cutout_center[1], 0))
    .hole(cutout_diameter, depth=extrude_height)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")
