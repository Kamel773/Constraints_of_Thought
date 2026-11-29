from cadquery import cq

# Step 1: Create a large cylinder with specified dimensions
large_cylinder = cq.Workplane("XY").circle(0.2351695).extrude(0.75)

# Step 2 & 4: Calculate and create the second cylinder
second_cylinder_height = 0.75 / 8
second_cylinder_diameter = 0.470339 / 4
second_cylinder = cq.Workplane("XY").circle(second_cylinder_diameter/2).extrude(second_cylinder_height)
second_cylinder = second_cylinder.translate((0, -0.247881, 0))

# Step 5 & 7: Calculate and create the third cylinder
third_cylinder_height = 2 * second_cylinder_height
third_cylinder_diameter = second_cylinder_diameter / 2
third_cylinder = cq.Workplane("XY").circle(third_cylinder_diameter/2).extrude(third_cylinder_height)
third_cylinder = third_cylinder.translate((0, -0.247881, 0))

# Step 8: Combine all cylinders into a single assembly
assembly = large_cylinder.union(second_cylinder).union(third_cylinder)

# Step 9: Rotate the assembly by -90 degrees around the Y-axis
rotated_assembly = assembly.rotate((0, 1, 0), (0, 0, 0), -90)

# Export the rotated assembly as an STL file
rotated_assembly.val().exportStl("Const.stl")