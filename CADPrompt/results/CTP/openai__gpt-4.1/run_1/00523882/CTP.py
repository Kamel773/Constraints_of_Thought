import cadquery as cq

# Create the first prism
prism1 = (
    cq.Workplane('XY')
    .polyline([
        (0, 0),
        (1.11043, 0),
        (0.55953, 0.625913),
        (0, 0.625913)
    ])
    .close()
    .extrude(1.0011)
)

# Create the second prism
prism2 = (
    cq.Workplane('XY')
    .polyline([
        (0, 0),
        (1.27908, 0),
        (0.619642, 0.75),
        (0, 0.75)
    ])
    .close()
    .extrude(0.201835)
)
# Rotate and translate the second prism
prism2 = prism2.rotate((0, 0, 0), (1, 0, 0), 90).translate((1.11043, 0, 0))

# Combine both solids into a compound
result = cq.Compound.makeCompound([prism1.val(), prism2.val()])

# Export the compound directly (no .val() on the result, because result is already a shape)
result.exportStl('CTP.stl')