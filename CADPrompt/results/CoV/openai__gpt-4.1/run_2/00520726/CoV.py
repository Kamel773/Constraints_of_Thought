import cadquery as cq

# Create the main block
block = cq.Workplane('XY').box(0.5, 0.5, 0.633333, centered=True)

# Create the cylinder on top of the block
cyl = (
    cq.Workplane('XY')
    .center(0, 0)
    .workplane(offset=0.633333/2)
    .circle(0.316667/2)
    .extrude(0.116667, both=False)
)

# Create the cavity (rectangular cutout)
cavity = (
    cq.Workplane('XY')
    .center(0, 0)
    .workplane(offset=-(0.633333/2) + 0.05 + 0.533333/2)
    .rect(0.411666, 0.411666)  # Removed invalid 'center' argument; default is centered
    .extrude(0.533333, both=False)
)

# Combine block and cylinder, cut cavity, and move to correct position
result = block.union(cyl).cut(cavity).translate((0, 0, 0.633333/2))

# Export the result to STL
result.val().exportStl('CoV.stl')