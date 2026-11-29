from cadquery import cq

# Create the first hexagon
result = (cq.Workplane("XY").polygon(6, 1.15342).extrude(0.249723))

# Create the second hexagon on top of the first one, rotated by 10 degrees
result = result.union(cq.Workplane("XY").transformed(rotate=(0, 0, 10)).polygon(6, 0.865066).extrude(0.199778))

# Create the third hexagon on top of the second one, rotated by 20 degrees
result = result.union(cq.Workplane("XY").transformed(rotate=(0, 0, 20)).polygon(6, 0.576711).extrude(0.099889))

# Create a triangle with an effective radius of approximately 0.228054 units, which corresponds to a side length of 0.3969 units (using the formula: side_length = 2 * radius * sin(π/3))
triangle_side_length = 2 * 0.228054 * (3 ** 0.5) / 3
result = result.union(cq.Workplane("XY").transformed(rotate=(0, 0, 30)).polygon(3, triangle_side_length).extrude(0.079911))

# Export the result as an STL file
result.val().exportStl("ToT.stl")