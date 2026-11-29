import cadquery as cq

# Parameters
tag_length = 0.75           # Length of rectangle (vertical direction)
tag_width = 0.75            # Width of rectangle (horizontal direction)
semi_diameter = 0.75        # Diameter of bottom semi-circle
extrude_height = 0.16071    # Thickness of the tag
hole_diameter = semi_diameter / 4  # 0.1875
hole_diameter = 0.267857    # As specified

# Start a 2D sketch on the XY plane
result = (
    cq.Workplane("XY")
    # Draw rectangle (top of tag)
    .rect(tag_width, tag_length)
    # Move to bottom center of rectangle
    .moveTo(0, -tag_length/2)
    # Draw semi-circle at the bottom
    .threePointArc((semi_diameter/2, -tag_length/2 - semi_diameter/2), (0, -tag_length/2 - semi_diameter))
    .threePointArc((-semi_diameter/2, -tag_length/2 - semi_diameter/2), (0, -tag_length/2))
    # Close the wire to form a filled U shape
    .close()
    # Extrude to required height
    .extrude(extrude_height)
)

# Make the hole at the center of the semi-circle
hole_center_y = -tag_length/2 - semi_diameter/2
result = (
    result.faces('>Z').workplane(centerOption='CenterOfMass')
    .center(0, hole_center_y)
    .hole(hole_diameter, depth=extrude_height)
)

# Export as STL
result.val().exportStl("CoT.stl")
