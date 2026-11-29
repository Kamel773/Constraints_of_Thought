import cadquery as cq
# Step 1: Sketch a right triangle on the XY plane
base = 1.04094
height = 0.465517
triangle = (
    cq.Workplane('XY')
    .polyline([(0, 0), (base, 0), (0, height), (0, 0)])
    .close()
)
# Step 2: Extrude the triangle by 0.75 units along the Z axis
result = triangle.extrude(0.75)
# Step 3: Export the solid as STL
result.val().exportStl("MCTS_with_CoT.stl")