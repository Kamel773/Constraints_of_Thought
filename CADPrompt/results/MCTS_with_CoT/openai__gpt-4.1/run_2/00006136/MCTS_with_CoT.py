import cadquery as cq
# Define triangle vertices: origin (0,0), base (1.04094,0), height (0,0.465517)
triangle = (
    cq.Workplane("XY")
    .polyline([(0,0), (1.04094,0), (0,0.465517), (0,0)])
    .close()
)
# Extrude the triangle to form a prism
result = triangle.extrude(0.75)
# Export the solid as STL
result.val().exportStl("MCTS_with_CoT.stl")