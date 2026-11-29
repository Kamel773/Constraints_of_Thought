from cadquery import cq

# Create a workplane to define the base of the object.
wp = cq.Workplane("XY").rect(1.125, 1.5).extrude(0.039474)

# Create two circular holes on the left side of the extruded rectangle, positioned at the top and bottom, with specified diameters and inset distances from the edges.
hole_diameter = 0.059211
hole_inset_length = 0.108553
hole_inset_width = 0.098684
hole1 = cq.Workplane("XY").circle(hole_diameter/2).extrude(0.039474)
hole1 = hole1.translate((hole_inset_length, hole_inset_width, 0))
hole2 = hole1.translate((0, 1.5 - 2*hole_inset_width, 0))

# Align and position the circular holes symmetrically on the left side of the rectangle, ensuring proper inset distances from the edges.
result = wp.cut(hole1).cut(hole2)

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")