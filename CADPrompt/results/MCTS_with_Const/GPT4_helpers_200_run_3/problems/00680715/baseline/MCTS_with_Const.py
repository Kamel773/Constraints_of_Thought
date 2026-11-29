import cadquery as cq
# Parameters
outer_diameter = 1.5
height = 0.00656
subtract_amount = 0.203459
inner_diameter = outer_diameter - 2 * subtract_amount
# Create outer cylinder
ring = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)
# Cut central hole
ring = ring.faces("<Z").workplane().hole(inner_diameter)
# Extrude along x-axis (move along x, i.e., reposition so center is at midpoint of height)
# The default extrusion is along Z; to simulate 'extrude along x-axis', we can rotate the ring so its axis aligns with X.
ring = ring.rotate((0, 0, 0), (0, 1, 0), 90)
# The center is already at the midpoint of its (original) height, so after rotation, it's still centered.
result = ring
result.val().exportStl("MCTS_with_Const.stl")