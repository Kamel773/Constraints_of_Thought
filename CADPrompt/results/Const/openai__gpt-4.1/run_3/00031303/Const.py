import cadquery as cq

# Dimensions
rect_length = 0.75  # Rectangle length (vertical direction)
rect_width = 0.75   # Rectangle width (horizontal direction)
extrude_height = 0.16071
semicircle_diameter = 0.75
semicircle_radius = semicircle_diameter / 2
cutout_diameter = semicircle_diameter / 4  # 0.1875
cutout_radius = cutout_diameter / 2

# STEP 1 & 2: Create rectangle and add semi-circle at the bottom
# We'll sketch on the XY plane. Place rectangle centered at origin (0,0).
# The semi-circle is at the bottom center of the rectangle.

# Create the main profile
sketch = (
    cq.Workplane("XY")
    # Draw rectangle centered at (0, semicircle_radius)
    .center(0, semicircle_radius)
    .rect(rect_width, rect_length)
    # Move to bottom center of rectangle
    .moveTo(0, -rect_length/2)
    # Draw semi-circle (arc from left to right)
    .radiusArc((semicircle_radius, -rect_length/2), semicircle_radius) # Right side
    .radiusArc((0, -rect_length/2), semicircle_radius) # Back to center
    .close()
)

# STEP 4: Extrude the sketch
solid = sketch.extrude(extrude_height)

# STEP 5: Make circular cutout at the center of the semi-circle (i.e., at (0, -rect_length/2))
cutout_center = (0, -rect_length/2, extrude_height/2)
cutout = (
    cq.Workplane("XY")
    .center(cutout_center[0], cutout_center[1])
    .circle(cutout_radius)
    .extrude(extrude_height)
)

# STEP 6: Subtract cutout to form the tag
final_object = solid.cut(cutout)

# Export
final_object.val().exportStl("Const.stl")