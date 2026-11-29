import cadquery as cq
outer_diameter = 1.5
height = 0.26068
reduction = 0.013033
inner_diameter = outer_diameter - 2 * reduction
# Create a solid cylinder along Z
ring = cq.Workplane('XY').circle(outer_diameter / 2).extrude(height)
# Cut central hole
ring = ring.faces('>Z').workplane().circle(inner_diameter / 2).cutThruAll()
# Re-orient: extrude along Y instead of Z
# Start on XZ, then extrude along Y
ring_y = cq.Workplane('XZ').circle(outer_diameter / 2).extrude(height)
ring_y = ring_y.faces('>Y').workplane().circle(inner_diameter / 2).cutThruAll()
result = ring_y
result.val().exportStl("MCTS_with_Const.stl")