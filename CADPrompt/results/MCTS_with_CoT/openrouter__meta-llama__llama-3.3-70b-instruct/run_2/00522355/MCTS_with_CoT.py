import cadquery as cq
# Create a large hollow cylinder with a height of 0.75 units and an outer diameter of 0.533654 units.
outer_diameter = 0.533654
inner_diameter = outer_diameter - 2 * 0.017308
height = 0.75
cylinder = (cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)
                 .faces("<Z").shell(-0.017308))
# Create a circle at the bottom of the cylinder to close it off.
bottom_circle = cq.Workplane("XY").circle(outer_diameter / 2).extrude(-0.01)
# Create a tiny hollow circle in the middle of the bottom circle with a diameter of 0.090144 units and a depth of 0.034616 units.
tiny_circle_diameter = 0.090144
tiny_circle_depth = 0.034616
tiny_circle = cq.Workplane("XY").circle(tiny_circle_diameter / 2).extrude(-tiny_circle_depth)
# Combine all the parts
tiny_hole = tiny_circle.cut(cq.Workplane("XY").circle(tiny_circle_diameter / 2 - 0.017308 / 2).extrude(-tiny_circle_depth))
result = cylinder.union(bottom_circle).union(tiny_hole)
# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")