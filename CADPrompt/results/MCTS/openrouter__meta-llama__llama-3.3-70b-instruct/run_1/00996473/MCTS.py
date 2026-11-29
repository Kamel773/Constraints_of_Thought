from cadquery import cq

# Step 1: Sketch a rectangle with a length of 1.5 units and a width of 0.40625 units as the base of the 3D object.
rect = cq.Workplane("XY").rect(1.5, 0.40625)

# Step 2: Extrude the sketched rectangle to a height of 0.023438 units to create the 3D rectangular object.
obj = rect.extrude(0.023438)

# Step 3: Create three small cylindrical holes with a diameter of 0.046875 units and position them in a triangular formation within the rectangle, using the specified padding values for alignment.
obj = (obj
     .faces("+Z").fillet(0.001)
     .faces("-Z").fillet(0.001)
)

hole1 = cq.Workplane("XY").circle(0.046875 / 2).extrude(0.023438)
obj = obj.cut(hole1.translate((0.242188, 0.039062, 0)))

hole2 = cq.Workplane("XY").circle(0.046875 / 2).extrude(0.023438)
obj = obj.cut(hole2.translate((1.5 - 0.242228 - 0.048699, 0.039062, 0)))

hole3 = cq.Workplane("XY").circle(0.046875 / 2).extrude(0.023438)
obj = obj.cut(hole3.translate((1.5 - 0.242228 - 0.048699 - 0.101562, 0.40625 - 0.039062 - 0.039062, 0)))

# Step 4: Translate the entire part upward by half the height of the rectangle to align its base with the origin in the Z-axis.
obj = obj.translate((0, 0, 0.023438 / 2))

# Save the output as an STL file
obj.val().exportStl("MCTS.stl")