# Import the necessary library
from cadquery import cq

# Step 1: Create a sketch of a circle for the base cylinder
base_cylinder = cq.Workplane("XY").circle(0.567213 / 2).extrude(0.5625)

# Step 2: Extrude the circle to form the base cylinder (already done in step 1)

# Step 3: Create a sketch of a smaller circle on the top face of the base cylinder
smaller_cylinder = base_cylinder.faces(">Z").workplane().circle(0.266022 / 2).extrude(0.1875)

# Step 4: Extrude the smaller circle to form the top cylinder (already done in step 3)

# Combine the base and top cylinders
result = base_cylinder.union(smaller_cylinder)

# Export the result as an STL file
result.val().exportStl("Const.stl")