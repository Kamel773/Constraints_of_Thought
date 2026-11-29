import cadquery as cq
# Create a long and thin cylinder with a diameter of 0.02262 units and a height of 0.75 units.
result = (cq.Workplane("XY").circle(0.02262 / 2).extrude(0.75))
# Create three circular holes within the cylinder, each with a diameter of 0.015476 units.
hole1 = cq.Workplane("XY").circle(0.015476 / 2).extrude(0.75)
hole2 = cq.Workplane("XY").circle(0.015476 / 2).extrude(0.75)
hole3 = cq.Workplane("XY").circle(0.015476 / 2).extrude(0.75)
# Position one hole near the top of the cylinder, and the other two near the bottom.
result = result - hole1.translate([0, 0, 0.75 - 0.004167])
result = result - hole2.translate([0, 0, 0.06399])
result = result - hole3.translate([0, 0, 0.123228])
# Rotate and translate the final assembly for proper orientation.
result = result.rotate([0, 0, 0], [0, 0, 1], 0).translate([0, 0, 0])
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")