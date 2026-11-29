from cadquery import cq

# Create the first hexagon
result = (cq.Workplane("XY").polygon(6, 1.15342).extrude(0.249723))

# Create the second hexagon on top of the first one with a slight rotation
result = result.union(cq.Workplane("XY").transformed(rotate=(0, 0, 10)).polygon(6, 0.865066).extrude(0.199778).translate((0, 0, 0.249723)))

# Create the third hexagon on top of the second one with a slight rotation
result = result.union(cq.Workplane("XY").transformed(rotate=(0, 0, 20)).polygon(6, 0.576711).extrude(0.099889).translate((0, 0, 0.249723 + 0.199778)))

# Create the triangle on top of the third hexagon with a slight rotation
# First, calculate the radius of the triangle using the formula: side_length = radius * sqrt(3)
triangle_side_length = 0.228054 * (3 ** 0.5)
result = result.union(cq.Workplane("XY").transformed(rotate=(0, 0, 30)).polygon(3, triangle_side_length).extrude(0.079911).translate((0, 0, 0.249723 + 0.199778 + 0.099889)))

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")