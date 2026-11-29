from cadquery import cq

# Step 1: Sketch a rectangle with a length of 1.5 units and a width of 0.40625 units as the base of the 3D object.
rect = cq.Workplane("XY").rect(1.5, 0.40625)

# Step 2: Extrude the sketched rectangle to a height of 0.023438 units to form the rectangular 3D object.
rect = rect.extrude(0.023438)

# Step 3: Create three small cylindrical holes with a diameter of 0.046875 units and position them in a triangular formation within the rectangle,
# using the specified padding values for precise placement.
hole1 = cq.Workplane("XY").circle(0.046875/2).extrude(0.023438)
hole1 = hole1.translate((0.242188, 0.039062, 0))
hole2 = hole1.translate((1.5 - 0.242188 - 0.242228, 0, 0))
hole3 = hole1.translate((1.5 - 0.242188 - 0.242228, -2*0.039062, 0))
holes = hole1.union(hole2).union(hole3)
rect = rect.cut(holes)

# Step 4: Translate the entire part up by half the height of the rectangle to align the base with the origin in the Z-axis.
result = rect.translate((0, 0, 0.023438/2))
result.val().exportStl("MCTS.stl")