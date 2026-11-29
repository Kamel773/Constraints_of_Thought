from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.21429 units and a width of 0.75 units.
rect = cq.Workplane("XY").rect(0.21429, 0.75)

# Step 2: Extrude the sketched rectangle to a height of 0.21429 units.
extruded_rect = rect.extrude(0.21429)

# Step 3: Create two cylindrical holes with a diameter of 0.05371 units, positioning them close to each end of the rectangle with a padding of 0.048699 units from the edges of the rectangle to the center of the holes.
hole1 = cq.Workplane("XY").circle(0.05371/2).extrude(0.21429)
hole2 = cq.Workplane("XY").circle(0.05371/2).extrude(0.21429)

# Position the holes
cylinder1 = hole1.translate((0.048699 + 0.05371/2, 0.75/2 - 0.05371/2, 0))
cylinder2 = hole2.translate((0.21429 - 0.048699 - 0.05371/2, 0.75/2 - 0.05371/2, 0))

# Cut the holes from the extruded rectangle
result = extruded_rect.cut(cylinder1).cut(cylinder2)

# Save the result as an STL file
result.val().exportStl("MCTS.stl")