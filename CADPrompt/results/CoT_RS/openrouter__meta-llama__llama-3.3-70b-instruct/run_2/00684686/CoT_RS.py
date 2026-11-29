from cadquery import cq

# Create a new CadQuery assembly
plate = cq.Workplane("XY").rect(0.231564, 0.028954).extrude(0.926255)

# Sketch a smaller rectangle inside the original rectangle
hole = (
    cq.Workplane("XY")
    .rect(0.057785, 0.0072385)
    .extrude(-0.479215)
    .translate((0, 0, 0.005463))
)

# Create a rectangular hole in the original object by subtracting the smaller rectangle
result = plate.cut(hole)

# Translate the entire part to achieve the desired placement
result = result.translate((-0.050509, -0.014477, 0.286873))

# Export the result as an STL file
result.val().exportStl("CoT_RS.stl")