import cadquery as cq

# Parameters
rect_length = 0.75  # Height of rectangle
rect_width = 0.75   # Width of rectangle
semi_diameter = 0.75
semi_radius = semi_diameter / 2
extrude_height = 0.16071
cutout_diameter = semi_diameter / 4  # 0.1875
cutout_radius = cutout_diameter / 2  # 0.09375

# Make the base U-shaped sketch
# Rectangle on top, semi-circle at bottom
result = (
    cq.Workplane("XY")
    # Draw rectangle, bottom left at (0,0)
    .rect(rect_width, rect_length)
    # Move to the bottom center
    .moveTo(0, -rect_length/2)
    # Draw semi-circle at the bottom
    .radiusArc((0, -rect_length/2 - semi_radius), -semi_radius)
    .radiusArc((0, -rect_length/2), -semi_radius)
    .close()
    .extrude(extrude_height)
)

# Cutout at the center of the semi-circle (bottom center)
result = (
    result.faces("<Z").workplane(centerOption="CenterOfMass")
    .center(0, -rect_length/2 - semi_radius)
    .hole(cutout_diameter, extrude_height)
)

# Export
result.val().exportStl("ToT.stl")