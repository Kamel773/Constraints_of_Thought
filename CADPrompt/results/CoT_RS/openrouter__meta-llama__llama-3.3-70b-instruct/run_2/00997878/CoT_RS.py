from cadquery import cq

# Define the parameters
length = 0.448905
width = 0.75
height = width / 2
hole_length = 0.328467
hole_width = 0.229927
space_between_holes = 0.104015
depth = 0.136861

# Sketch the rectangle
rect = cq.Workplane("XY").rect(length, width).extrude(depth)

# Create the holes
hole1 = cq.Workplane("XY").moveTo((length/2 - hole_length/2 - space_between_holes/2), (width/2 - hole_width/2)).rect(hole_length, hole_width).extrude(depth)
hole2 = cq.Workplane("XY").moveTo((length/2 + space_between_holes/2 + hole_length/2), (width/2 - hole_width/2)).rect(hole_length, hole_width).extrude(depth)

# Subtract the holes from the rectangle and then fillet
sketch = rect.cut(hole1).cut(hole2).fillet(0.01)

# Save to STL file
sketch.val().exportStl("CoT_RS.stl")