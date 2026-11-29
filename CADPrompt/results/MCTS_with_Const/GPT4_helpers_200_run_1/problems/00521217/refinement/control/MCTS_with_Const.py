import cadquery as cq
large_diameter = 0.059646
large_height = 0.750036
small_diameter = large_diameter / 2
small_height = large_height * 5
# Create the large cylinder
large_cyl = cq.Workplane('XY').circle(large_diameter / 2).extrude(large_height)
# Create the small, longer cylinder on the bottom face of the large cylinder
small_cyl = (
    cq.Workplane('XY')
    .workplane(offset=-(small_height))
    .circle(small_diameter / 2)
    .extrude(small_height)
)
# Move the large cylinder up so its bottom is flush with the top of the small cylinder
large_cyl = large_cyl.translate((0, 0, small_height))
# Combine both cylinders
result = small_cyl.union(large_cyl)
result.val().exportStl("MCTS_with_Const.stl")