import cadquery as cq

main_len = 0.636792
main_wid = 0.56638

tab_len = main_len + 0.113207 * 2

tab_wid = 0.141509
height = 0.099057
hole_dia = 0.318396

# Start with the main rectangle and extrude it to a solid
w = cq.Workplane('XY').rect(main_len, main_wid).extrude(height)

# Add one tab at the top
w = w.union(
    cq.Workplane('XY').center(0, main_wid / 2).rect(tab_len, tab_wid).extrude(height)
)

# Add one tab at the bottom
w = w.union(
    cq.Workplane('XY').center(0, -main_wid / 2).rect(tab_len, tab_wid).extrude(height)
)

# Drill the hole
result = w.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_dia)

# Export to STL
result.val().exportStl('CoV.stl')