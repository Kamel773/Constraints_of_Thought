import cadquery as cq
# Dimensions
large_dia = 0.059646
large_h = 0.750036
small_dia = large_dia / 2
small_h = large_h * 5
# Create main (large) cylinder
result = cq.Workplane("XY").circle(large_dia/2).extrude(large_h)
# Add smaller, longer cylinder at the bottom, concentrically
result = result.faces("<Z").workplane().circle(small_dia/2).extrude(-small_h)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")