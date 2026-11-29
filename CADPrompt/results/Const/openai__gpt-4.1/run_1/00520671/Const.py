import cadquery as cq

# Step 1: Create the base cylinder
base_diameter = 1.5
base_height = 0.06
base_radius = base_diameter / 2.0
base_cyl = cq.Workplane("XY").circle(base_radius).extrude(base_height)

# Step 2: Create the second (top) cylinder, concentric with base
second_diameter = 0.75
second_height = 0.375
top_radius = second_diameter / 2.0
top_cyl = (
    cq.Workplane("XY")
    .circle(top_radius)
    .extrude(second_height)
)

# Step 3: Union the two cylinders
solid = base_cyl.union(top_cyl)

# Step 4: Create the rectangular prism (used as cutting shape)
rect_length = 0.21    # X
rect_width = 0.45     # Y
rect_height = base_height + 0.001  # ensure it cuts fully through the base

# Step 5: Position the rectangle
# It's placed on the right side of the second cylinder, with 0.12 padding from the base's right edge
# So its min X = base_radius - 0.12 - rect_length
# Center Y on base (i.e., at Y=0)
rect_min_x = base_radius - 0.12 - rect_length
rect_center_x = rect_min_x + rect_length / 2.0
rect_center_y = 0.0
rect_center_z = rect_height / 2.0

rect_prism = (
    cq.Workplane("XY")
    .center(rect_center_x, rect_center_y)
    .box(rect_length, rect_width, rect_height, centered=(True, True, False))
)

# Step 6: Subtract the rectangle from the solid
final_solid = solid.cut(rect_prism)

# Export the result
final_solid.val().exportStl("Const.stl")