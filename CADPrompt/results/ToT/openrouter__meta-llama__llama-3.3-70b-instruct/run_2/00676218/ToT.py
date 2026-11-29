from cadquery import cq

# Create a square-shaped 3D object
result = (
    cq.Workplane('XY')
    .rect(1.5, 1.5)
    .extrude(0.023438)
    .faces('>Z')
    .rect(1.5 - 0.05625 * 2, 1.5 - 0.05625 * 2)
    .extrude(0.023438)
)

# Save the result as an STL file
result.val().exportStl('ToT.stl')