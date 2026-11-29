import cadquery as cq

main_length = 0.636792
main_width = 0.56638
tab_length = main_length + 2 * 0.113207
tab_width = 0.141509
extrude_height = 0.099057
hole_diameter = 0.318396

# Create the main body rectangle and immediately make it a solid
base = cq.Workplane('XY').rect(main_length, main_width).extrude(extrude_height)

# Create the tabs as solids
up_tab = (
    cq.Workplane('XY')
    .rect(tab_length, tab_width)
    .extrude(extrude_height)
    .translate((0, main_width / 2 + tab_width / 2, 0))
)
down_tab = (
    cq.Workplane('XY')
    .rect(tab_length, tab_width)
    .extrude(extrude_height)
    .translate((0, -main_width / 2 - tab_width / 2, 0))
)

# Union the tabs and base (now all are solids)
shape3d = base.union(up_tab).union(down_tab)

# Select only >Z face (top face), then create a workplane and hole at the CenterOfMass
final = shape3d.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diameter)

# Export
final.val().exportStl('CTP.stl')