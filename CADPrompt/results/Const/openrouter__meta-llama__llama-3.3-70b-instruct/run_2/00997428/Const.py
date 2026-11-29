from cadquery import cq

# Step 1: Sketch a circle for the outer cylinder with a specified diameter
outer_cylinder_diameter = 0.503822
outer_cylinder = cq.Workplane("XY").circle(outer_cylinder_diameter / 2).extrude(0.75)

# Step 2: Extrude the outer circle vertically to form the outer cylinder
# Already done in Step 1

# Step 3: Sketch a smaller circle for the inner cylinder with a specified diameter
inner_cylinder_diameter = 0.426316
inner_cylinder = cq.Workplane("XY").circle(inner_cylinder_diameter / 2).extrude(-0.710526)

# Step 4: Negatively extrude the inner circle downwards to create a hollow space
# Already done in Step 3

# Step 5: Create a horizontal cylindrical rod with specified dimensions
rod_diameter = 0.05921
rod_length = 0.631579
rod = cq.Workplane("XY").circle(rod_diameter / 2).extrude(rod_length)

# Step 6: Position the rod through the cylinder with a specified margin from the top edge
result = outer_cylinder.cut(inner_cylinder)
result = result.faces(">Z").workplane().center(0, 0).circle(rod_diameter / 2).extrude(rod_length, both=True)

# Save the result as an STL file
result.val().exportStl("Const.stl")