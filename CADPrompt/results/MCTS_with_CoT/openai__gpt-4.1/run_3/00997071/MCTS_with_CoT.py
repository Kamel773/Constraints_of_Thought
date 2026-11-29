import cadquery as cq

# Dimensions
main_length = 0.636792
main_width = 0.56638
extrude_height = 0.099057
hole_diameter = 0.318396

# Extension rectangle dimensions
ext_length = main_length + 0.113207*2  # = 0.863206
ext_width = 0.141509

# Start sketching on the XY plane
wp = cq.Workplane('XY')

# Draw main rectangle centered at origin
wp = wp.rect(main_length, main_width)

# Calculate Y offset for side extensions (centered on long edges)
ext_offset = (main_width/2) + (ext_width/2)

# Add top extension
wp = wp.rect(ext_length, ext_width).translate((0, ext_offset))
# Add bottom extension
wp = wp.rect(ext_length, ext_width).translate((0, -ext_offset))

# Combine all shapes and extrude
profile = wp.combine()
solid = profile.extrude(extrude_height)

# Cut central hole
solid = solid.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diameter)

# Export to STL
solid.val().exportStl("MCTS_with_CoT.stl")