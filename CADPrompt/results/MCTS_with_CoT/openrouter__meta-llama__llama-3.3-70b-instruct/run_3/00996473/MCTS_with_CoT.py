import cadquery as cq
# Step 1: Create a rectangle with a length of 1.5 units and a width of 0.40625 units as the base of the object.
rect = cq.Workplane("XY").rect(1.5, 0.40625)
# Step 2: Extrude the rectangle to a height of 0.023438 units to create the 3D rectangular object.
result = rect.extrude(0.023438)
# Step 3: Create three small cylindrical holes within the rectangle, positioned in a triangular formation with specified padding from the edges.
hole1 = cq.Workplane("XY").circle(0.046875 / 2).extrude(0.023438).translate([0.242188, 0.039062, 0])
hole2 = cq.Workplane("XY").circle(0.046875 / 2).extrude(0.023438).translate([1.5 - 0.242228, 0.40625 - 0.039062 - 0.046875, 0])
hole3 = cq.Workplane("XY").circle(0.046875 / 2).extrude(0.023438).translate([1.5 - 0.242228, 0.039062, 0])
result = result - hole1 - hole2 - hole3
# Step 4: Translate the entire part so that the base of the rectangle aligns with the origin in the Z-axis by moving it up by half the height of the rectangle.
result = result.translate([0, 0, 0.023438 / 2])
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")