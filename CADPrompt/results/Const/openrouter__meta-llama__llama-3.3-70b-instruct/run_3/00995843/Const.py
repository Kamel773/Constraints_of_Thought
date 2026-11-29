from cadquery import cq

# Step 1: Create a sketch of a circle with a specified diameter
result = cq.Workplane('XY').circle(0.567213 / 2).extrude(0.5625)

# Step 2: Extrude the circle to form a cylinder with a specified height
# Already done in step 1

# Step 3: Draw a smaller circle on the top face of the cylinder with half the diameter of the original circle
cq.Workplane('XY').circle(0.266022 / 2)

# Step 4: Extrude the smaller circle outward to form a smaller cylinder
small_cylinder = cq.Workplane('XY').circle(0.266022 / 2).extrude(0.1875)

# Combine the two cylinders
combined = result.union(small_cylinder.translate((0, 0, 0.5625)))

# Save the output as an STL file
combined.val().exportStl("Const.stl")