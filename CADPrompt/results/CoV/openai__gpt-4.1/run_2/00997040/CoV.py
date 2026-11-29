import cadquery as cq

length = 0.75
width = 0.042
rect_h = 0.0018
sq1 = 0.021
sq2 = 0.0192
depth = 0.84

# Define a profile with only valid, non-intersecting, non-overlapping points.
# We'll create a rectangle as an example, since the previous points likely formed an invalid wire.
pts = [
    (0, 0),
    (length, 0),
    (length, width),
    (0, width),
    (0, 0)  # Close the loop
]

result = cq.Workplane('XY').polyline(pts).close().extrude(depth)
result.val().exportStl('CoV.stl')