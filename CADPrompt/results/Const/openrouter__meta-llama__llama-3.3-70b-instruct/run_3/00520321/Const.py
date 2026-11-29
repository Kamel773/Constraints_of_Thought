from cadquery import cq

# Step 1: Create a rectangular prism with specified dimensions.
length = 1.23418
width = 0.617188
height = 0.75
prism = cq.Workplane('XY').rect(length, width).extrude(height)

# Step 2: Calculate the diameter of the cylinders based on the length of the prism.
cylinder_diameter = 0.380469

# Step 3: Define the height of the cylinders.
cylinder_height = 0.140625

# Step 4: Position the cylinders symmetrically at the bottom of the prism.
padding = 0.118359
cylinder1 = cq.Workplane('XY').circle(cylinder_diameter / 2).extrude(cylinder_height).translate([(length - 2 * (cylinder_diameter / 2 + padding)) / 2, 0, 0])
cylinder2 = cq.Workplane('XY').circle(cylinder_diameter / 2).extrude(cylinder_height).translate([-(length - 2 * (cylinder_diameter / 2 + padding)) / 2, 0, 0])

# Step 5: Connect the cylinders to the center of the prism's bottom face.
# This is implicitly handled by the positioning in step 4.

# Step 6: Combine the prism and cylinders into a single object using Boolean operations.
object = prism.union(cylinder1).union(cylinder2)

# Export the object as an STL file.
object.val().exportStl('Const.stl')