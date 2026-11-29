import cadquery as cq

# Dimensions
tag_length = 0.75         # Rectangle length (vertical direction)
tag_width = 0.75          # Rectangle width (horizontal direction)
semi_diameter = 0.75      # Diameter of semi-circle
extrude_height = 0.16071
cutout_diameter = semi_diameter / 4  # 0.1875

# Create the 2D profile: rectangle + closed semi-circle at the bottom
result = (
    cq.Workplane("XY")
    # Draw the rectangle with its bottom edge at y = -tag_length/2
    .moveTo(0, -(tag_length/2 - semi_diameter/2))
    .rect(tag_width, tag_length - semi_diameter)
    # Move to left end of bottom edge
    .moveTo(-tag_width/2, -tag_length/2 + semi_diameter/2)
    # Draw the semicircle (from left to right along bottom)
    .threePointArc((0, -tag_length/2), (tag_width/2, -tag_length/2 + semi_diameter/2))
    .close()
    .extrude(extrude_height)
)

# Cut the hole at the center of the semicircle at the bottom
result = (
    result.faces("<Z").workplane()
    .moveTo(0, -tag_length/2)
    .hole(cutout_diameter, extrude_height)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")
