from cadquery import cq

# Step 1: Create a larger base cylinder
base_cylinder = cq.Workplane("XY").circle(0.75).extrude(0.114796)

# Step 2: Create a smaller top cylinder
smaller_cylinder = cq.Workplane("XY").circle(0.589285).extrude(0.306123)

# Step 3: Position the smaller cylinder on top of the larger one
smaller_cylinder = smaller_cylinder.translate((0, 0, 0.114796))

# Step 4: Combine the two cylinders into a single 3D object
result = base_cylinder.union(smaller_cylinder)

# Export the result as an STL file
result.val().exportStl("Const.stl")