import cadquery as cq
length = 0.74999
width = 0.73843
height = 0.11078
fillet_radius = 0.038
# First create the rectangle and extrude it
solid = cq.Workplane('XY').rect(length, width).extrude(height)
# Now fillet the vertical edges
filleted = solid.edges('|Z').fillet(fillet_radius)
filleted.val().exportStl('MCTS_with_CoT.stl')