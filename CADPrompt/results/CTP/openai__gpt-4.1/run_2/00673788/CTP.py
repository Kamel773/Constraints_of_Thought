import cadquery as cq

# Create the main solid by extruding a rectangle
main_solid = cq.Workplane('XY').rect(1.5, 1.5).extrude(0.09375)

# Create the profile to cut as a wire, then extrude to make a solid for cutting
cut_profile = (
    cq.Workplane('XY')
    .polyline([(1.5, 0), (0.375, 0), (1.5, 1.3125)])
    .close()
    .extrude(0.09375)
)

# Subtract the cut solid from the main solid
result = main_solid.cut(cut_profile)

# Export to STL
result.val().exportStl('CTP.stl')