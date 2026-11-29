from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 0.25
width = 0.75
height = 0.02
base_plate = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: The extrusion is already done in step 1, so no need to repeat it.

# Step 3: Draw two small circles on one end of the rectangle.
circle_diameter = 0.07
circle_count = 2
alignment = "side_by_side"
circles = cq.Workplane("XY").moveTo(-length/2 + circle_diameter/2, -width/2 + circle_diameter/2).circle(circle_diameter/2).moveTo(length/2 - circle_diameter/2, -width/2 + circle_diameter/2).circle(circle_diameter/2)

# Step 4: Extrude the circles upwards to form two small cylinders.
extrude_height = 0.04
shape = "circle"
cylinders = circles.extrude(extrude_height)

# Step 5: Ensure the cylinders are placed on the rectangle and next to each other.
cylinder_placement = "on_rectangle"
cylinder_alignment = "adjacent"
result = base_plate.union(cylinders)
result.val().exportStl("Const.stl")