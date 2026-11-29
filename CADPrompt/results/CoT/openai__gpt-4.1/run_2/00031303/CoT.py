import cadquery as cq

# Parameters
tag_length = 0.75         # rectangle height (Y direction)
tag_width = 0.75          # rectangle width (X direction)
semi_diameter = 0.75      # semi-circle diameter
extrude_height = 0.16071
cutout_diameter = semi_diameter / 4  # 0.1875
cutout_diameter = 0.267857  # as specified

# Create the 2D profile of the tag
# The bottom will be a semi-circle, the top will be a straight line
# We'll sketch on the XY plane, with the bottom of the tag at Y=0
result = (
    cq.Workplane("XY")
    # Draw the rectangle (from Y=semi_diameter/2 to Y=semi_diameter/2+tag_length)
    .moveTo(-tag_width/2, semi_diameter/2)
    .lineTo(-tag_width/2, semi_diameter/2 + tag_length)
    .lineTo(tag_width/2, semi_diameter/2 + tag_length)
    .lineTo(tag_width/2, semi_diameter/2)
    # Draw the semi-circle at the bottom
    .threePointArc((semi_diameter/2, 0), (0, -semi_diameter/2))
    .threePointArc((-semi_diameter/2, 0), (-tag_width/2, semi_diameter/2))
    .close()
    # Extrude the tag profile
    .extrude(extrude_height)
)

# Make the circular cutout at the center of the semi-circle
# The center is at (0, 0), starting from the bottom of the tag
result = (
    result.faces("<Z").workplane(centerOption='CenterOfMass')
    .center(0, 0)
    .hole(cutout_diameter, extrude_height)
)

# Export the result as an STL file
result.val().exportStl("CoT.stl")
