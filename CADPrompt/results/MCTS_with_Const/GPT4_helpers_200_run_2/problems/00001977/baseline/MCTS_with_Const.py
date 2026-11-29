import cadquery as cq
# Step 1: Draw a right triangle with base and height 0.20312 units on the XY plane
triangle = (
    cq.Workplane("XY")
    .polyline([(0, 0), (0.20312, 0), (0, 0.20312), (0, 0)])
    .close()
)
# Step 2: Extrude the right triangle profile by 0.75 units
solid = triangle.extrude(0.75)
# Step 3: Rotate the extruded solid by -90 degrees around the Y axis
result = solid.rotate((0, 0, 0), (0, 1, 0), -90)
result.val().exportStl("MCTS_with_Const.stl")