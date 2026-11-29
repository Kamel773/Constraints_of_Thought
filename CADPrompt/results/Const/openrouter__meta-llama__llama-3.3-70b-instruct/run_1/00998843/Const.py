from cadquery import cq

# Step 1: Create a sketch of the lower rectangular base
lower_base = cq.Workplane("XY").rect(0.5, 0.75)

# Step 2: Extrude the lower rectangular base to a specified height
lower_base = lower_base.extrude(0.15)

# Step 3: Sketch the upper rectangular block on top of the lower base
upper_base = cq.Workplane("XY").rect(0.5, 0.35).translate((0, 0.2, 0.15))

# Step 4: Extrude the upper rectangular block upwards
upper_base = upper_base.extrude(0.15)

# Step 5: Create a circular hole through the center of the upper block
hole = cq.Workplane("XY").circle(0.1).extrude(0.3).translate((0, 0.2, 0.15))

# Step 6: Ensure the hole passes through both the upper and lower blocks
result = lower_base.union(upper_base).cut(hole)

# Step 7: Adjust the position of the model to align with the origin
result = result.translate((0, -0.2, -0.075))

# Export the result
result.val().exportStl("Const.stl")