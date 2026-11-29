from cadquery import cq

# Step 1: Create a rectangular base plate for the first step of the pedestal.
base_length = 0.75
base_width = 0.658737
base_height = 0.284211
base = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

# Step 2: Create a smaller rectangular plate for the second step of the pedestal.
second_length = 0.347368
second_width = 0.658737
second_height = 0.135789
second_step = cq.Workplane("XY").rect(second_length, second_width).extrude(second_height)

# Step 3: Align the second step on top of the first step to form a connected profile.
profile = base.union(second_step.translate(((base_length - second_length) / 2, 0, base_height)))

# Step 4: Extrude the connected profile to create the 3D model of the two-step pedestal.
# Since we are working in 3D space and have already created the 3D shapes in previous steps,
# we can directly export the result without additional extrusion.
result = profile

# Export the result as an STL file.
result.val().exportStl("Const.stl")