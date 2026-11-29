import cadquery as cq
outer_diameter = 1.5
height = 0.00656
wall_thickness = 0.203459
inner_diameter = outer_diameter - 2 * wall_thickness
# Create outer cylinder
result = cq.Workplane('XY').circle(outer_diameter / 2).extrude(height)
# Cut central hole
result = result.faces('>Z').workplane().circle(inner_diameter / 2).cutThruAll()
# Move so that the center of the ring is at x=height/2 (extrude along x-axis, center at midpoint of height)
result = result.rotate((0,0,0),(0,1,0),90).translate((height/2,0,0))
result.val().exportStl("MCTS_with_Const.stl")