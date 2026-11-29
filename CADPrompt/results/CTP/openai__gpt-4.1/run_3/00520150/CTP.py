import cadquery as cq

outer_length = 0.75
outer_width = 0.75
height = 0.1875
leg_width = outer_width / 2

# Create two solids separately by extruding each and then union them
solid1 = cq.Workplane('XY').rect(outer_length, leg_width, forConstruction=False).extrude(height)
solid2 = cq.Workplane('XY').rect(leg_width, outer_width, forConstruction=False).extrude(height)

result = solid1.union(solid2)

# Export as STL
result.val().exportStl('CTP.stl')