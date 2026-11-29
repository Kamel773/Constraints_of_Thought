import cadquery as cq

# Create a square base
square_base = cq.Workplane('XY').rect(1.3125, 1.3125).extrude(0.0625)

# Create holes
holes = (
    cq.Workplane('XY')
    .pushPoints([(0.15625, 0.15625), (0.15625, 1.15625), (1.15625, 0.15625), (1.15625, 1.15625)])
    .circle(0.025)
    .extrude(-0.0625)
)

# Create a cylinder
cylinder = (
    cq.Workplane('XY')
    .circle(0.5)
    .extrude(0.6875)
    .cut(cq.Workplane('XY').circle(0.46875).extrude(0.6875))
)

# Cut holes from the square base and union with the cylinder
result = square_base.cut(holes).union(cylinder)

# Translate the result
result = result.translate((0, 0, 0.03125))

# Export the result as an STL file
result.val().exportStl('CoV.stl')