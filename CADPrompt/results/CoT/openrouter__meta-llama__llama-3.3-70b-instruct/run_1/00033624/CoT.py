from cadquery import cq

# Create a rectangle
rect = cq.Workplane("XY").rect(0.21429, 0.75)

# Extrude the rectangle
extruded_rect = rect.extrude(0.21429)

# Create two cylindrical holes
hole1 = (
    cq.Workplane("XY")
    .pushPoints([(0.048699 + 0.0268555, 0.375)])
    .circle(0.05371 / 2).extrude(0.21429)
)

hole2 = (
    cq.Workplane("XY")
    .pushPoints([(0.21429 - 0.048699 - 0.0268555, 0.375)])
    .circle(0.05371 / 2).extrude(0.21429)
)

# Subtract the holes from the extruded rectangle
result = extruded_rect.cut(hole1).cut(hole2)

# Save the result as an STL file
result.val().exportStl("CoT.stl")