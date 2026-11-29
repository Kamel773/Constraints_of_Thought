from cadquery import cq

diameter_1 = 0.38527
height_1 = 0.256849
diameter_2 = 0.256849
height_2 = 0.493151

# Create the first cylinder
result = (cq.Workplane("XY").circle(diameter_1/2).extrude(height_1))

cylinder_1 = result

cylinder_2 = (cq.Workplane("XY").circle(diameter_2/2).extrude(height_2))

# Align and combine the cylinders
combined = cylinder_1.union(cylinder_2.translate((0, 0, height_1)))

# Export the result as an STL file
combined.val().exportStl("Const.stl")