from cadquery import cq

cq = cq
# Create the first hexagon
result = (cq.Workplane("XY")
           .polygon(6, 1.15342)
           .extrude(0.249723)
           )

# Create the second hexagon on top of the first one, rotated by 10 degrees
result = (result
           .workplane(offset=0.249723)
           .transformed(rotate=(0, 0, 10))
           .polygon(6, 0.865066)
           .extrude(0.199778)
           )

# Create the third hexagon on top of the second one, rotated by 20 degrees
result = (result
           .workplane(offset=0.249723 + 0.199778)
           .transformed(rotate=(0, 0, 20))
           .polygon(6, 0.576711)
           .extrude(0.099889)
           )

# Create the triangle on top of the third hexagon, rotated by 30 degrees
# The side length of the triangle can be calculated using the formula side_length = radius * sqrt(3)
# Given the effective radius of approximately 0.228054 units, the side length would be
side_length = 0.228054 * (3 ** 0.5)
result = (result
           .workplane(offset=0.249723 + 0.199778 + 0.099889)
           .transformed(rotate=(0, 0, 30))
           .polygon(3, side_length)
           .extrude(0.079911)
           )

# Export the result to an STL file
result.val().exportStl("ToT.stl")