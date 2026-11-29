from cadquery import cq

# Step 1: Sketch a circle for the outer cylinder with a specified diameter
outer_cylinder_diameter = 0.503822
outer_cylinder = cq.Workplane("XY").circle(outer_cylinder_diameter / 2).extrude(0.75)

# Step 2: Extrude the outer circle vertically to form the outer cylinder
outer_cylinder = outer_cylinder.faces("<Z").fillet(0.01)

# Step 3: Sketch a smaller circle inside the first one for the hollow space
diameter_hollow = 0.426316
hollow = cq.Workplane("XY").circle(diameter_hollow / 2).extrude(-0.710526)

# Step 4: Negatively extrude the smaller circle to create the hollow space
hollow = hollow.faces("<Z").fillet(0.01)

# Step 5: Create a horizontal cylindrical rod with specified dimensions
diameter_rod = 0.05921
length_rod = 0.631579
rod = cq.Workplane("XY").circle(diameter_rod / 2).extrude(length_rod)

# Step 6: Position the rod through each side of the cylinder towards the top
rod = rod.translate((0, 0, 0.75 - 0.049342 - diameter_rod / 2))

# Combine all parts into a single object
result = outer_cylinder.cut(hollow).union(rod)

# Export the result as an STL file
result.val().exportStl("Const.stl")