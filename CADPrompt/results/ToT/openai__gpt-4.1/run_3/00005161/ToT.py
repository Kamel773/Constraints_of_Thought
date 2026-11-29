import cadquery as cq

# First cylinder parameters
base_diameter = 0.38527
base_height = 0.256849

# Second cylinder parameters
second_diameter = 0.256849
second_height = 0.493151

# Create the base cylinder
result = cq.Workplane('XY').circle(base_diameter / 2).extrude(base_height)

# Add the second cylinder on top of the base (centered on base circle)
result = result.faces('>Z').workplane().circle(second_diameter / 2).extrude(second_height)

# Export to STL
result.val().exportStl('ToT.stl')