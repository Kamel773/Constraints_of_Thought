import cadquery as cq
# Step 1: Create a right triangle with base 0.75 and height 0.75 in the ZX plane
triangle = (
    cq.Workplane("YZ")
    .polyline([(0, 0), (0.75, 0), (0, 0.75), (0, 0)])
    .close()
)
# Step 2: Extrude the triangle by 0.03 units along the Y-axis (perpendicular to ZX plane)
prism = triangle.extrude(0.03, both=False)
# Step 3: Translate the prism along the Y-axis by -0.015 units to center it
prism_centered = prism.translate((0, -0.015, 0))
# Export the final solid
prism_centered.val().exportStl("MCTS_with_CoT.stl")