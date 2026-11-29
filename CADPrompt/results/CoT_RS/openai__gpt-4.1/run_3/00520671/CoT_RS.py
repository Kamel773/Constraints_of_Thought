import cadquery as cq

# Step 1: Create the base cylinder (diameter 1.5, height 0.06)
base_cyl = cq.Workplane("XY").circle(1.5/2).extrude(0.06)

# Step 2: Create the second cylinder (diameter 0.75, height 0.375) centered on the base
second_cyl = cq.Workplane("XY").circle(0.75/2).extrude(0.375)

# Combine the two cylinders
result = base_cyl.union(second_cyl)

# Step 3: Cut a rectangle from the first cylinder
# Rectangle dimensions: length=0.21 (x), width=0.45 (y), extrude through base (height at least 0.06)
# It should be on the right side of the second cylinder, padding 0.12 units from the edge of the base cylinder
# The X coordinate of the far edge of the base is 1.5/2 = 0.75
# Rectangle should be inset by 0.12, so its far edge is at 0.75 - 0.12 = 0.63
# Rectangle's center x = 0.63 - (0.21/2) = 0.525
# Centered in Y (y=0)
rect_center_x = 0.63 - (0.21/2)
rect_center_y = 0

rect = (cq.Workplane("XY")
         .center(rect_center_x, rect_center_y)
         .rect(0.21, 0.45)
         .extrude(0.08))  # extrude a bit more than base height to ensure through cut

# Subtract the rectangle from the result
final = result.cut(rect)

# Export
final.val().exportStl("CoT_RS.stl")