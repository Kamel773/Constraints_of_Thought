from cadquery import Assembly, Color,cq

# Step 1: Sketch a rectangle with a length of 1.5 units and a width of 0.40625 units as the base of the 3D object.
rect = cq.Workplane("XY").rect(1.5, 0.40625)

# Step 2: Extrude the sketched rectangle to a height of 0.023438 units to create the rectangular 3D object.
rect = rect.extrude(0.023438)

# Step 3: Create three small cylindrical holes with a diameter of 0.046875 units and position them in a triangular formation within the rectangle.
hole1 = cq.Workplane("XY").circle(0.046875 / 2).extrude(0.023438)
hole2 = cq.Workplane("XY").circle(0.046875 / 2).extrude(0.023438)
hole3 = cq.Workplane("XY").circle(0.046875 / 2).extrude(0.023438)

# Position the holes using the specified padding values
hole1 = hole1.translate((0.242188 + 0.048699, 0.039062, 0))
hole2 = hole2.translate((1.5 - 0.242228 - 0.048699 - 0.046875/2, 0.039062 + 0.046875/2, 0))
hole3 = hole3.translate((1.5 - 0.242228 - 0.048699 - 0.046875/2, 0.039062 - 0.046875/2, 0))

# Cut the holes from the rectangular 3D object
rect = rect.cut(hole1).cut(hole2).cut(hole3)

# Step 4: Translate the entire part up by half the height of the rectangle to align the base with the origin in the Z-axis.
rect = rect.translate((0, 0, 0.023438 / 2))

# Export the final 3D object as an STL file
rect.val().exportStl("MCTS.stl")