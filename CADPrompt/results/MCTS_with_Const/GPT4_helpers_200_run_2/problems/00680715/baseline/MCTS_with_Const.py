import cadquery as cq
outer_diameter = 1.5
ring_thickness = 0.203459
height = 0.00656
inner_diameter = outer_diameter - 2 * ring_thickness
# Create the ring on the YZ plane (so extrusion is along X)
ring_2d = cq.Workplane('YZ').circle(outer_diameter / 2).circle(inner_diameter / 2)
# Extrude along X by 'height'
ring_3d = ring_2d.extrude(height)
# Move so that the center of the ring aligns with the midpoint of its height
result = ring_3d.translate((height / 2, 0, 0))
result.val().exportStl("MCTS_with_Const.stl")