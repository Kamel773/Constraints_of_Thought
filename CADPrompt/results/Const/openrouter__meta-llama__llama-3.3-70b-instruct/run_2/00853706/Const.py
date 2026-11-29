from cadquery import cq

# Step 1: Create the first hexagon
hex1 = (cq.Workplane("XY").polygon(6, 1.15342).extrude(0.249723))

# Step 2: Create the second smaller hexagon on top of the first hexagon with a slight rotation
hex2 = (hex1.faces("<Z").workplane().rotate(10, 0, 0).polygon(6, 0.865066).extrude(0.199778))

# Step 3: Create the third even smaller hexagon on top of the second hexagon with a different slight rotation
hex3 = (hex2.faces("<Z").workplane().rotate(20, 0, 0).polygon(6, 0.576711).extrude(0.099889))

# Step 4: Calculate the effective radius of the triangle and create the triangle on top of the third hexagon with another slight rotation
triangle = (hex3.faces("<Z").workplane().rotate(30, 0, 0).polygon(3, 0.228054 * 2 / (3 ** 0.5)).extrude(0.079911))

# Combine all shapes into a single solid object
result = hex1.union(hex2).union(hex3).union(triangle)

# Export the result as an STL file
result.val().exportStl("Const.stl")