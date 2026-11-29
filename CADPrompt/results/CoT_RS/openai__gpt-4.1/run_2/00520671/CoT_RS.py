import cadquery as cq

# Step 1: Create the base cylinder (diameter=1.5, height=0.06)
base_cyl = cq.Workplane("XY").circle(1.5/2).extrude(0.06)

# Step 2: Create the second cylinder (diameter=0.75, height=0.375) and place it at the center
cyl2 = cq.Workplane("XY").circle(0.75/2).extrude(0.375)

# Combine both cylinders (the second one sits on top of the first, sharing the same center)
model = base_cyl.union(cyl2)

# Step 3: Cut a small rectangle from the base cylinder (not from the tall cylinder)
# Rectangle: length=0.21 (X), width=0.45 (Y)
# Position: right side of the second cylinder, 0.12 units from the edge of the base cylinder
base_radius = 1.5 / 2
pad = 0.12
rect_length = 0.21
rect_width = 0.45
# The X position is: (base_radius - pad - rect_length/2)
rect_center_x = base_radius - pad - rect_length/2
rect_center_y = 0
# Make rectangle tall enough to cut all the way through
rect_height = 1.0

# Cut the rectangle
cut_rect = (
    cq.Workplane("XY")
    .center(rect_center_x, rect_center_y)
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

final_model = model.cut(cut_rect)

# Export to STL
final_model.val().exportStl("CoT_RS.stl")