from cadquery import cq

# Step 1: Create the first hexagon
hexagon_1 = (cq.Workplane("XY").polygon(6, 1.15342).extrude(0.249723))

# Step 2: Create the second smaller hexagon on top of the first hexagon
hexagon_2 = (cq.Workplane("XY").transformed(rotate=(0, 0, 10)).polygon(6, 0.865066).extrude(0.199778).translate((0, 0, 0.249723)))

# Step 3: Create the third even smaller hexagon on top of the second hexagon
hexagon_3 = (cq.Workplane("XY").transformed(rotate=(0, 0, 20)).polygon(6, 0.576711).extrude(0.099889).translate((0, 0, 0.249723 + 0.199778)))

# Step 4: Create a triangle on top of the third hexagon
triangle_4 = (cq.Workplane("XY").transformed(rotate=(0, 0, 30)).polygon(3, 0.228054 * 2 / (3 ** 0.5)).extrude(0.079911).translate((0, 0, 0.249723 + 0.199778 + 0.099889)))

# Combine all shapes
result = hexagon_1.union(hexagon_2).union(hexagon_3).union(triangle_4)

# Export the result as an STL file
result.val().exportStl("Const.stl")