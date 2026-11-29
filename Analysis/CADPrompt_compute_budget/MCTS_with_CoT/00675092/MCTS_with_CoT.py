import cadquery as cq
# Step 1: Sketch a right triangle with base 0.75 and height 0.75 in the ZX plane
triangle_points = [(0, 0), (0.75, 0), (0, 0.75)]
triangle_wire = cq.Workplane("XZ").polyline(triangle_points).close()
# Step 2: Extrude the triangle by 0.03 units along the Y-axis
prism = triangle_wire.extrude(0.03, both=False)
# Step 3: Translate the prism along Y to center it at Y=0
prism = prism.translate((0, -0.03/2, 0))
prism.val().exportStl("MCTS_with_CoT.stl")