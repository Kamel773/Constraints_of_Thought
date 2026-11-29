import cadquery as cq
# Define triangle vertices: origin (0,0), base (1.04094,0), height (0,0.465517)
triangle_pts = [(0,0), (1.04094,0), (0,0.465517)]
result = (
    cq.Workplane('XY')
    .polyline(triangle_pts)
    .close()
    .extrude(0.75)
)
result.val().exportStl("MCTS_with_CoT.stl")