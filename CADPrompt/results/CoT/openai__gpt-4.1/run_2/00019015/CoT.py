import cadquery as cq

# Step 1: Create the cylinder
cylinder_height = 0.468766
cylinder_diameter = 1.31858
cylinder = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)

# Step 2: Create the rectangular prism (box)
prism_length = 1.5
prism_width = 0.1875
prism_height = 0.075
prism = (cq.Workplane("XY")
         .box(prism_length, prism_width, prism_height, centered=(True, True, True)))

# Step 3: Position the prism horizontally and align its center above the center of the cylinder
offset_z = cylinder_height / 2 + prism_height / 2
prism = prism.translate((0, 0, offset_z))

# Step 4: Combine the cylinder and the prism
result = cylinder.union(prism)

# Step 5: Export the result as STL
result.val().exportStl("CoT.stl")
