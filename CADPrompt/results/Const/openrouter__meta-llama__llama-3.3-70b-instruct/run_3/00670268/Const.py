from cadquery import cq

# Step 1: Create the large cylinder
large_cylinder = cq.Workplane("XY").circle(0.2351695).extrude(0.75)

# Step 2: Calculate the dimensions of the second cylinder
height_2 = 0.082627
radius_2 = 0.152542 / 2

# Step 3: Position the second cylinder
second_cylinder = (cq.Workplane("XY")
                       .circle(radius_2)
                       .extrude(height_2)
                       .translate([0, 0, -0.75/2 - 0.247881]))

# Step 4: Calculate the dimensions of the third cylinder
height_3 = 2 * height_2
radius_3 = radius_2 / 2

# Step 5: Position the third cylinder
third_cylinder = (cq.Workplane("XY")
                      .circle(radius_3)
                      .extrude(height_3)
                      .translate([0, 0, -0.75/2 - 0.247881 + height_2]))

# Step 6: Rotate the entire assembly
assembly = large_cylinder.union(second_cylinder).union(third_cylinder)
rotated_assembly = assembly.rotateAboutCenter((0,1,0), -90)

# Step 7: Export the final object
rotated_assembly.val().exportStl("Const.stl")