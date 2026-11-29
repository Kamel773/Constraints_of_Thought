import cadquery as cq

length = 0.636792
width = 0.56638
tab_length = length + 0.113207 * 2
tab_width = 0.141509
thickness = 0.099057
hole_dia = 0.318396

# Create the main rectangle (wire)
main_rect = cq.Workplane('XY').rect(length, width)
# Add the tabs (also wires)
tab1 = cq.Workplane('XY').center(0, (width / 2) + (tab_width / 2)).rect(tab_length, tab_width)
tab2 = cq.Workplane('XY').center(0, -(width / 2) - (tab_width / 2)).rect(tab_length, tab_width)

# Combine as wires by adding their wire objects to a single workplane
profile = (
    cq.Workplane('XY')
    .add(main_rect.objects)
    .add(tab1.objects)
    .add(tab2.objects)
    .consolidateWires()
    .close()
    .faces()
    .first()
)
solid = profile.extrude(thickness)

# Drill a hole through the center
result = solid.faces('>Z or <Z').workplane(centerOption='CenterOfMass').hole(hole_dia)

# Export to STL
result.val().exportStl('CoV.stl')