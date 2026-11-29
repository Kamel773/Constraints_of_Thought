from cadquery import cq

# Step 1: Sketch a circle with a specified diameter
circle = cq.Workplane("XY").circle(0.358436 / 2).extrude(0.1)
# Step 2-3: Sketch a long thin rectangle at the edge of the circle
rectangle = (
    cq.Workplane("XY")
    .rect(0.192347, 0.592709)
    .extrude(7 * 0.592709)
    .translate((0, -0.02193, 0))
)
# Step 4: Create a small circular hole near the top edge of the rectangle
hole = (
    cq.Workplane("XY")
    .circle(0.052367 / 2)
    .extrude(7 * 0.592709 + 0.1)
    .translate((0, 0.592709 - 0.048552 - 0.052367/ 2, 7 * 0.592709 / 2 + 0.05))
)
# Step 5-6: Ensure the sketch forms a closed area and extrude to a specified depth
result = (
    circle
    .union(rectangle)
    .cut(hole)
    .faces("<Z")
    .fillet(0.01)
    .faces(">Z")
    .fillet(0.01)
)
# Export the result to an STL file
result.val().exportStl("Const.stl")