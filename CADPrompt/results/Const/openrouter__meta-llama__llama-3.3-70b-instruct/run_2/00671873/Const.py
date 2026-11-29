from cadquery import cq

# Step 1: Create the base rectangle of the pedestal
base_length = 0.75
base_width = 0.658737
base_height = 0.284211
base = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

# Step 2: Create the second step rectangle on top of the base
second_step_length = 0.347368
second_step_width = 0.658737
second_step_height = 0.135789
second_step = (cq.Workplane("XY")
               .rect(second_step_length, second_step_width)
               .extrude(second_step_height)
               .translate((base_length / 2 - second_step_length / 2, 0, base_height)))

# Step 3: Connect the two rectangles to form a single side profile
side_profile = base.union(second_step)

# Step 4: Extrude the side profile to create the 3D model of the pedestal
pedestal = side_profile.faces("<Z").extrude(base_width)

# Export the 3D model as an STL file
pedestal.val().exportStl("Const.stl")