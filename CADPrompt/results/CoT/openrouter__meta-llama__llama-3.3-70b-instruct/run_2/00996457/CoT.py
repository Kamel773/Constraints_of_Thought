from cadquery import cq

# Create the larger circles
larger_circle1 = cq.Workplane("XY").circle(0.489821).extrude(0.006808)
larger_circle2 = cq.Workplane("XY").circle(0.489821).translate((0.260308, 0, 0)).extrude(0.00688)

# Create the smaller circles for cutouts
smaller_circle1 = cq.Workplane("XY").circle(0.319623).extrude(0.006808)
smaller_circle2 = cq.Workplane("XY").circle(0.319623).translate((0.260308, 0, 0)).extrude(0.006808)

# Combine the larger circles and subtract the smaller circles
shape = (larger_circle1.union(larger_circle2)).cut(smaller_circle1.union(smaller_circle2))

# Save the output as an STL file
shape.val().exportStl("CoT.stl")