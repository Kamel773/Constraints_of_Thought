import cadquery as cq

# Dimensions
large_dia = 0.059646
large_height = 0.750036
small_dia = large_dia / 2  # 0.029823
small_height = large_height * 5  # 3.75018

# Create the large cylinder
result = cq.Workplane("XY").circle(large_dia / 2).extrude(large_height)

# Create the small, longer cylinder on the bottom of the first cylinder
result = result.faces("<Z").workplane().circle(small_dia / 2).extrude(-small_height)

# Export to STL
result.val().exportStl("ToT.stl")