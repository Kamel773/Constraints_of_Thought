import cadquery as cq

cube_len = 0.747683
prism_base = 0.498375
prism_height = 0.498375

cube = cq.Workplane('XY').box(cube_len, cube_len, cube_len, combine=True, centered=(False, False, False)).val()
prism = cq.Workplane('XY').polyline([(0, 0), (prism_base, 0), (0, prism_height)]).close().extrude(cube_len).val()

compound = cq.Compound.makeCompound([cube, prism])

# Export the compound using its own exportStl method (no .val() needed)
compound.exportStl('CTP.stl')