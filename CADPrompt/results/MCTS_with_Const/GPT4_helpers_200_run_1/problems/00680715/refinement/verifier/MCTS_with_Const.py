import cadquery as cq
outer_diameter = 1.5
height = 0.00656
wall_thickness = 0.203459
inner_diameter = outer_diameter - 2 * wall_thickness
# Create the ring by subtracting an inner cylinder from an outer cylinder, both extruded along Z
outer = cq.Workplane('XY').circle(outer_diameter / 2).extrude(height)
inner = cq.Workplane('XY').circle(inner_diameter / 2).extrude(height)
ring = outer.cut(inner)
# Reorient so the height is along X-axis (extrude along X)
ring = ring.rotate((0,0,0), (0,1,0), 90)
# Move so the center of the ring aligns with the midpoint of its height (now along X)
ring = ring.translate((height/2, 0, 0))
result = ring
result.val().exportStl('MCTS_with_Const.stl')
