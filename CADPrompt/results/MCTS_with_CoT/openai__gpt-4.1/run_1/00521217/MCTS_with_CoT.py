import cadquery as cq
# Dimensions
large_diameter = 0.059646
large_height = 0.750036
small_diameter = large_diameter / 2
small_height = large_height * 5
# Create main large cylinder
main_cyl = cq.Workplane('XY').circle(large_diameter / 2).extrude(large_height)
# Create the smaller, longer cylinder on the bottom face, concentric
small_cyl = (
    cq.Workplane('XY')
    .workplane(offset=-small_height)
    .circle(small_diameter / 2).extrude(small_height)
)
# Fuse the two cylinders
result = main_cyl.union(small_cyl)
result.val().exportStl("MCTS_with_CoT.stl")