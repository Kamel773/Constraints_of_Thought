from cadquery import cq

cq = cq
# Create the first hexagon
hex1 = cq.Workplane("XY").polygon(6, 1.15342).extrude(0.249723)

# Create the second hexagon on top of the first one, rotated by 10 degrees
hex2 = (cq.Workplane("XY")
         .transformed(rotate=(0, 0, 10))
         .polygon(6, 0.865066)
         .extrude(0.199778)
         .translate((0, 0, 0.249723)))

# Create the third hexagon on top of the second one, rotated by 20 degrees
hex3 = (cq.Workplane("XY")
         .transformed(rotate=(0, 0, 20))
         .polygon(6, 0.576711)
         .extrude(0.099889)
         .translate((0, 0, 0.249723 + 0.199778)))

# Create the triangle on top of the third hexagon, rotated by 30 degrees
# First, calculate the radius from the side length using the formula for the side length of an equilateral triangle: side_length = radius * sqrt(3)
triangle_radius = 0.228054
triangle_side_length = triangle_radius * (3 ** 0.5)
triangle = (cq.Workplane("XY")
            .transformed(rotate=(0, 0, 30))
            .polygon(3, triangle_side_length)
            .extrude(0.079911)
            .translate((0, 0, 0.249723 + 0.199778 + 0.099889)))

# Combine all the shapes into one
result = hex1.union(hex2).union(hex3).union(triangle)

# Save the result to an STL file
result.val().exportStl("CoT.stl")