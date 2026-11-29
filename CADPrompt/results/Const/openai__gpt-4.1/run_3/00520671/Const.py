import cadquery as cq

# Step 1: Create the main base cylinder
base_diameter = 1.5
base_height = 0.06
base = cq.Workplane("XY").circle(base_diameter / 2).extrude(base_height)

# Step 2: Create the smaller, raised cylinder centered on the base
raised_diameter = 0.75
raised_height = 0.375
raised_cylinder = (
    cq.Workplane("XY")
    .circle(raised_diameter / 2)
    .extrude(raised_height)
    .translate((0, 0, base_height))
)

# Step 3: Define the cutting rectangle
rect_length = 0.21  # Along X (length)
rect_width = 0.45   # Along Y (width)
rect_height = base_height + 0.001  # Just slightly taller to guarantee through-cut

# Step 4: Position the rectangle on the right side of the second cylinder, with 0.12 padding from base edge
# Right edge of base: base_diameter / 2
# Right edge of rect: rect_center_x + rect_length/2
# So: rect_center_x + rect_length/2 = base_diameter/2 - 0.12
#     rect_center_x = base_diameter/2 - 0.12 - rect_length/2
rect_center_x = (base_diameter / 2) - 0.12 - (rect_length / 2)
rect_center_y = 0  # Centered on Y
rect_center_z = rect_height / 2  # To sit on base
cut_rect = (
    cq.Workplane("XY")
    .center(rect_center_x, rect_center_y)
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Step 5: Subtract the rectangle from the base cylinder
base_with_cutout = base.cut(cut_rect)

# Step 6: Unite the raised cylinder with the modified base
final_object = base_with_cutout.union(raised_cylinder)

# Export the solid
final_object.val().exportStl("Const.stl")