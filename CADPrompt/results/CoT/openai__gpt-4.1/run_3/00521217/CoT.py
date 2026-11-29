import cadquery as cq

# Dimensions
large_diameter = 0.059646
large_height = 0.750036
small_diameter = large_diameter / 2  # 0.029823
small_height = large_height * 5     # 3.75018

# Create the large cylinder
result = cq.Workplane("XY").circle(large_diameter / 2).extrude(large_height)

# Create the small cylinder on the bottom of the first cylinder
result = result.faces("<Z").workplane().circle(small_diameter / 2).extrude(-small_height)

# Export as STL
result.val().exportStl("CoT.stl")