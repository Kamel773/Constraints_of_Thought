from cadquery import cq

cq_wp = cq.Workplane("XY")
# Create the large cylinder
large_cylinder = cq_wp.cylinder(0.470339 / 2, 0.75).translate((0, 0, 0))
# Create the second cylinder
second_cylinder = cq_wp.cylinder(0.152542 / 2, 0.082627).translate((0, -0.247881, 0.75 - 0.082627 / 2))
# Create the third cylinder
third_cylinder = cq_wp.cylinder(0.075981 / 2, 0.190678).translate((0, -0.247881, 0.75 - 0.082627 / 2 - 0.190678 / 2))
# Combine the cylinders
assembly = large_cylinder.union(second_cylinder).union(third_cylinder)
# Rotate the assembly
rotated_assembly = assembly.rotate((0, 1, 0), (0, 0, 0), -90)
# Export the assembly as STL
rotated_assembly.val().exportStl("ToT.stl")