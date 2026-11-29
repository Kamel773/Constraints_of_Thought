import cadquery as cq

# Step 1: Define main rectangle for the tag body
rect_length = 0.75
rect_width = 0.75

# Step 2: Define semicircle at bottom of rectangle
semicircle_diameter = 0.75
semicircle_radius = semicircle_diameter / 2

# Step 4: Extrusion height
extrude_height = 0.16071

# Step 5: Cutout parameters
cutout_diameter = semicircle_diameter / 4  # 0.1875
cutout_radius = cutout_diameter / 2

# Create the base 2D profile (Step 3)
tag_profile = (
    cq.Workplane("XY")
    # Draw rectangle centered at origin
    .rect(rect_length, rect_width)
    # Move to bottom edge center
    .moveTo(0, -rect_width / 2)
    # Draw semicircular arc (counterclockwise, left to right)
    .radiusArc((semicircle_radius, -rect_width / 2), semicircle_radius)
    .radiusArc((0, -rect_width / 2), semicircle_radius)
    .close()
)

# Extrude the 2D profile (Step 4)
tag_solid = tag_profile.extrude(extrude_height)

# Create the cutout at the center of the semicircle (Step 5)
# The center is at (0, -rect_width/2)
tag_with_hole = (
    tag_solid.faces("<Z").workplane(centerOption="CenterOfMass")
    .center(0, -rect_width / 2)
    .hole(cutout_diameter, depth=extrude_height)
)

# Export the result as STL
cq.exporters.export(tag_with_hole.val(), "Const.stl")