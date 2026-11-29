from cadquery import Assembly, Color, Workplane

# Define the parameters
large_cylinder_height = 0.75
large_cylinder_diameter = 0.470339
small_cylinder_height = large_cylinder_height / 8
small_cylinder_diameter = large_cylinder_diameter / 4
third_cylinder_height = small_cylinder_height * 2
third_cylinder_diameter = small_cylinder_diameter / 2
padding =0.247881

# Create the large cylinder
large_cylinder = Workplane('XY').cylinder(large_cylinder_diameter / 2, large_cylinder_height)

# Create the small cylinder
small_cylinder = (Workplane('XY').cylinder(small_cylinder_diameter / 2, small_cylinder_height)
                   .translate((0, -large_cylinder_height/2 + small_cylinder_height/2 + padding, 0)))

# Create the third cylinder
third_cylinder = (Workplane('XY').cylinder(third_cylinder_diameter / 2, third_cylinder_height)
                  .translate((0, -large_cylinder_height/2 + small_cylinder_height/2 + third_cylinder_height/2 + padding, 0)))

# Combine the cylinders into an assembly
assembly = (Assembly()
             .add(large_cylinder)
             .add(small_cylinder)
             .add(third_cylinder))

# Rotate the assembly
rotated_assembly = assembly.val().rotate((0,1,0), (0,0,0), -90)

# Export the assembly as an STL file
rotated_assembly.val().exportStl("CoT_RS.stl")