import cadquery as cq

# Define dimensions
main_length = 0.636792
main_width = 0.56638
protrusion_length = main_length + 2 * 0.113207
protrusion_width = 0.141509
extrude_height = 0.099057
hole_diameter = 0.318396

y_offset = (main_width / 2) + (protrusion_width / 2)

# Create the main rectangle and protrusions and combine using union (no combine argument)
r1 = cq.Workplane('XY').rect(main_length, main_width).extrude(extrude_height)
r2 = cq.Workplane('XY').rect(protrusion_length, protrusion_width).translate((0, y_offset, 0)).extrude(extrude_height)
r3 = cq.Workplane('XY').rect(protrusion_length, protrusion_width).translate((0, -y_offset, 0)).extrude(extrude_height)

# Combine 3D solids using union
solid = r1.union(r2).union(r3)

# Drill the hole
result = solid.faces('>Z or <Z').workplane(centerOption='CenterOfMass').hole(hole_diameter)

# Export as STL
result.val().exportStl('CTP.stl')