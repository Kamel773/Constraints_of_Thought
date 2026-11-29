import cadquery as cq

# Define parameters
large_radius = 0.489821
small_radius = 0.319623
offset = 0.260308
extrude_height = 0.006808

# Create the two large overlapping circles and make a face
sketch = (
    cq.Workplane("XY")
    .center(-offset / 2, 0)
    .circle(large_radius)
    .center(offset, 0)
    .circle(large_radius)
    .toPending()
    .consolidateWires()  # Optional: CQ >= 2.1, else omit this line
    .extrude(extrude_height)
)

# Create the two small circles for holes (cutouts) at the same centers
cutouts = (
    cq.Workplane("XY")
    .center(-offset / 2, 0)
    .circle(small_radius)
    .center(offset, 0)
    .circle(small_radius)
    .toPending()
    .consolidateWires()  # Optional: CQ >= 2.1, else omit this line
    .extrude(extrude_height + 1)  # ensure the cut passes all the way through
)

# Cut the holes out of the main shape
result = sketch.cut(cutouts)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")
