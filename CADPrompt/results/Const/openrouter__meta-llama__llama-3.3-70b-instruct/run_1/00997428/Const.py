from cadquery import cq

diameter_outer = 0.503822
height_outer = 0.75
diameter_inner = 0.426316
height_hollow = -0.710526
diameter_rod = 0.05921
length_rod = 0.631579
top_margin = 0.049342

# Create the outer cylinder
outer_cylinder = (cq.Workplane("XY").circle(diameter_outer / 2).extrude(height_outer))

# Create the inner cylinder
inner_cylinder = (cq.Workplane("XY").circle(diameter_inner / 2).extrude(height_hollow))

# Create the hollow space
hollow_space = outer_cylinder.cut(inner_cylinder)

# Create the horizontal cylindrical rod
rod = (cq.Workplane("XY").circle(diameter_rod / 2).extrude(length_rod).translate((0, 0, height_outer - top_margin)))

# Combine the hollow space and the rod
result = hollow_space.union(rod)

# Export the result
result.val().exportStl("Const.stl")