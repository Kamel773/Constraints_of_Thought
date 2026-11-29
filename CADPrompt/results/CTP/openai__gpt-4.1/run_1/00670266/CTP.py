import cadquery as cq

# Create the base rectangle and extrude first
result = (
    cq.Workplane('XY')
    .rect(1.08869, 0.870954)
    .extrude(0.108869)
    # Select edges (not vertices) for fillet, here we use all edges for demonstration
    .edges()
    .fillet(0.217746)
    .faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .center(0.228625 - 1.08869/2, 0.7729715 - 0.870954/2)
    .hole(0.195965)
)

result.val().exportStl('CTP.stl')