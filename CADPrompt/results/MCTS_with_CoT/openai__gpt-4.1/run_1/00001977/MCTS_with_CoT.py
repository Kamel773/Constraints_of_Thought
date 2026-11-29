import cadquery as cq
# Step 1: Sketch a right triangle with base and height 0.20312 units on the XY plane
base = 0.20312
height = 0.20312
triangle = (
    cq.Workplane("XY")
    .polyline([(0, 0), (base, 0), (0, height), (0, 0)])
    .close()
)
# Step 2: Extrude the triangle to a height of 0.75 units
extruded = triangle.extrude(0.75)
# Step 3: Rotate the extruded triangle by -90 degrees around the Y-axis
rotated = extruded.rotate((0,0,0), (0,1,0), -90)
rotated.val().exportStl("MCTS_with_CoT.stl")