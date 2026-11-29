import cadquery as cq
large_diameter = 0.059646
large_height = 0.750036
small_diameter = large_diameter / 2
small_height = large_height * 5
# Create the large cylinder
result = cq.Workplane("XY").circle(large_diameter / 2).extrude(large_height)
# Create the smaller, longer cylinder on the bottom face, fully extruded below base
result = result.union(
    cq.Workplane("XY")
    .circle(small_diameter / 2)
    .extrude(-small_height)
)
result.val().exportStl("MCTS_with_Const.stl")
