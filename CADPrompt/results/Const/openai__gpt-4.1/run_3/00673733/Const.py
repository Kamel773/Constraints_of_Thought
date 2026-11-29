import cadquery as cq

# Parameters
cyl_diameter = 0.249945
cyl_height = 0.75
z_offset = 0.125404
center_y_offset = -cyl_height / 2

# Step 1: Create the first cylinder (main body)
first_cylinder = cq.Workplane('XY').cylinder(cyl_height, cyl_diameter)

# Step 2: Create the second cylinder (same dimensions)
second_cylinder = cq.Workplane('XY').cylinder(cyl_height, cyl_diameter)

# Step 3: Translate the second cylinder along Z-axis
second_cylinder_translated = second_cylinder.translate((0, 0, z_offset))

# Step 4: Subtract the translated second cylinder from the first to create the crescent
crescent = first_cylinder.cut(second_cylinder_translated)

# Step 5: Translate the crescent in the negative Y direction to center it
crescent_centered = crescent.translate((0, center_y_offset, 0))

# Export the result
crescent_centered.val().exportStl("Const.stl")