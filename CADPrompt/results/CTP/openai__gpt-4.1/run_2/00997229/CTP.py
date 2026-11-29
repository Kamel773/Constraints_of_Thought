import cadquery as cq

handle_length = 0.848067
handle_width = 0.197368
end1_outer_diameter = 0.157782
end2_outer_diameter = 0.196626
wrench_thickness = 0.025
hole_diameter = 0.094737

# 1. Create the main handle as a rectangle and add circles to both ends as a single 2D profile
profile = (
    cq.Workplane('XY')
    .rect(handle_length, handle_width)
    .moveTo(-handle_length/2, 0).circle(end1_outer_diameter/2)
    .moveTo(handle_length/2, 0).circle(end2_outer_diameter/2)
)

# 2. Extrude the combined profile
result = profile.extrude(wrench_thickness)

# 3. Drill holes at both ends
result = result.faces('>Z').workplane().pushPoints([(-handle_length/2,0),(handle_length/2,0)]).hole(hole_diameter)

# 4. Export to STL
result.val().exportStl('CTP.stl')