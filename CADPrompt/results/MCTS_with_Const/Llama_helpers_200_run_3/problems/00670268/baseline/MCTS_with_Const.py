import cadquery as cq
from cadquery import exporters
# Define the parameters
large_cylinder_height = 0.75
large_cylinder_diameter = 0.470339
small_cylinder_height = 0.082627
small_cylinder_diameter = 0.152542
third_cylinder_height = 0.190678
third_cylinder_diameter = 0.075981
padding = 0.247881
# Create the large cylinder
large_cylinder = (cq.Workplane("XY")
                     .circle(large_cylinder_diameter / 2)
                     .extrude(large_cylinder_height))
# Create the smaller cylinder
small_cylinder = (cq.Workplane("XY")
                   .circle(small_cylinder_diameter / 2)
                   .extrude(small_cylinder_height))
# Position the smaller cylinder
small_cylinder = small_cylinder.translate((0, -large_cylinder_diameter/2 + padding + small_cylinder_diameter/2, large_cylinder_height - small_cylinder_height))
# Create the third cylinder
third_cylinder = (cq.Workplane("XY")
                  .circle(third_cylinder_diameter / 2)
                  .extrude(third_cylinder_height))
# Position the third cylinder
third_cylinder = third_cylinder.translate((0, -large_cylinder_diameter/2 + padding + small_cylinder_diameter/2, large_cylinder_height - small_cylinder_height - third_cylinder_height))
# Combine the cylinders
result = large_cylinder.union(small_cylinder).union(third_cylinder)
# Rotate the assembly
result = result.rotate((0,1,0), (0,0,0), -90)
# Export the result
result.val().exportStl("MCTS_with_Const.stl")