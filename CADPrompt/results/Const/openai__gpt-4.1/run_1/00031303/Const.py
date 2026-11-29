import cadquery as cq

# Parameters
rect_width = 0.75
rect_length = 0.75
semicircle_diameter = 0.75
extrude_height = 0.16071
cutout_diameter = semicircle_diameter / 4  # 0.1875

# Step 1 & 2: Create rectangle and add semicircle at bottom
# We'll sketch on the XY plane, rectangle centered at origin
# Rectangle top edge: y = +rect_length/2, bottom edge: y = -rect_length/2

# Start with a workplane centered at the rectangle center
wp = cq.Workplane("XY")

# Draw the rectangle
profile = (
    wp.rect(rect_width, rect_length)
    # Move to bottom center of rectangle (y = -rect_length/2)
    .moveTo(0, -rect_length/2)
    # Draw the semicircle (180 deg arc, counterclockwise)
    .threePointArc((semicircle_diameter/2, -rect_length/2 - semicircle_diameter/2), (0, -rect_length/2 - semicircle_diameter))
    .threePointArc((-semicircle_diameter/2, -rect_length/2 - semicircle_diameter/2), (0, -rect_length/2))
    .close()
)

# Step 4: Extrude the U-shaped profile
solid = profile.extrude(extrude_height)

# Step 5: Find the center of the semicircle
# It's at (0, -rect_length/2 - semicircle_diameter/2)
cutout_center_x = 0
cutout_center_y = -rect_length/2 - semicircle_diameter/2

# Step 6: Create the circular cutout at the center of the semicircle
cutout = (
    cq.Workplane("XY")
    .center(cutout_center_x, cutout_center_y)
    .circle(cutout_diameter/2)
    .extrude(extrude_height)
)

# Step 7: Subtract the cutout from the tag body
final_object = solid.cut(cutout)

# Export as STL
final_object.val().exportStl("Const.stl")