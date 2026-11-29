import cadquery as cq
outer_diameter = 1.5
height = 0.00656
wall_thickness = 0.203459
inner_diameter = outer_diameter - 2 * wall_thickness
# Create outer cylinder (the base ring)
ring = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)
# Cut inner hole
ring = ring.faces("<Z").workplane().hole(inner_diameter)
# Extrude along x-axis: reorient so the height (thickness) is along x
result = ring.rotate((0, 0, 0), (0, 1, 0), 90)
# Move so center of ring aligns with midpoint of its height (now along x)
result = result.translate((height / 2, 0, 0))
result.val().exportStl("MCTS_with_Const.stl")