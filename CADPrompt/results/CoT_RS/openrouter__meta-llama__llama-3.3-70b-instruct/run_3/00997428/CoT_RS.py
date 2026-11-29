from cadquery import cq

# Create a new CadQuery assembly
# assembly = cq.Assembly()  # Removed this line as it's not necessary for this script

# Sketch a circle with a diameter of 0.503822 units and extrude it vertically to a height of 0.75 units to form the outer cylinder
outer_cylinder = cq.Workplane("XY").circle(0.503822 / 2).extrude(0.75)

# Sketch a smaller circle inside the first one with a diameter of 0.426316 units and negatively extrude it downwards by 0.710526 units to create a hollow space inside the cylinder
hollow_cylinder = cq.Workplane("XY").circle(0.426316 / 2).extrude(-0.710526)

# Create the hollow cylindrical object resembling a bucket by subtracting the hollow cylinder from the outer cylinder
bucket = outer_cylinder.cut(hollow_cylinder)

# Create a horizontal cylindrical rod with a diameter of 0.05921 units and a length of 0.631579 units
rod = cq.Workplane("XY").circle(0.05921 / 2).extrude(0.631579)

# Position the rod such that it passes through each side of the cylinder, placing it towards the top with a margin of 0.049342 units from the top edge of the cylinder
rod_positioned = rod.translate((0, 0, 0.75 - 0.049342 - 0.05921 / 2))

# Combine the bucket and the rod to form the final object
final_object = bucket.union(rod_positioned)

# Save the final object as an STL file
final_object.val().exportStl("CoT_RS.stl")