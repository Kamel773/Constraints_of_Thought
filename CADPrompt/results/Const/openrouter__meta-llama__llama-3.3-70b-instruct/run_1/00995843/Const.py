from cadquery import cq

# Step 1: Create a sketch of a circle with a specified diameter
radius = 0.567213 / 2
result = cq.Workplane('XY').circle(radius).extrude(0.5625)

# Step 2: Extrude the circle to form a cylinder with a specified height
# Already done in Step 1

# Step 3: Draw another circle centered at the same point with half the diameter of the original circle
smaller_radius = 0.266022 / 2
smaller_circle = cq.Workplane('XY').circle(smaller_radius)

# Step 4: Extrude the smaller circle outward to form a smaller cylinder sitting atop the larger cylinder
smaller_cylinder = smaller_circle.extrude(0.1875)
result = result.union(smaller_cylinder.translate((0, 0, 0.5625)))

# Export the result as an STL file
result.val().exportStl("Const.stl")