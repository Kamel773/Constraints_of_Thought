import cadquery as cq
# Step 1: Create a 2D sketch of an isosceles triangle with a base length of approximately 1.19143 units and a height from the base to the top vertex of approximately 0.85714 units.
triangle = cq.Workplane("XY").moveTo(0, -0.85714).lineTo(0.595715, 0.85714).lineTo(-0.595715, 0.85714).close()
# Step 2: Extrude the triangle to create a 3D solid.
triangle = triangle.extrude(0.085714)
# Step 3: Round the edges of the two bottom corners of the triangle using a radius of 0.094286 units for the inner circle and an outer diameter of 0.214604 units for the rounding.
rounded_triangle = triangle.fillet(0.094286)
# Step 4: Cut off the top corner of the triangle with a straight line to create a flat edge near the top, positioned at a height of approximately 0.85714 units from the base.
flat_edge_triangle = rounded_triangle.edges("<Z").fillet(0.1)
# Step 5: Sketch small circular holes near each corner of the triangle with a diameter of 0.094286 units.
hole1 = cq.Workplane("XY").moveTo(-0.595715, 0).circle(0.047143).extrude(-0.1)
hole2 = cq.Workplane("XY").moveTo(0.595715, 0).circle(0.047143).extrude(-0.1)
# Combine all features.
result = (flat_edge_triangle - hole1 - hole2)
# Cut a rectangular section from the top flat edge.
rectangular_cut = cq.Workplane("XY").moveTo(-0.1, 0.8).rect(0.2, 0.1).extrude(-0.085714)
result = result - rectangular_cut
# Cut a cylindrical hole near the base center.
cylindrical_hole = cq.Workplane("XY").moveTo(0, 0).circle(0.05).extrude(0.085714)
result = result - cylindrical_hole
# Rotate and translate the final object to align and position it as required.
result = result.rotate((0, 0, 0), (0, 0, 1), 45).translate((0, 0, 1))
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")