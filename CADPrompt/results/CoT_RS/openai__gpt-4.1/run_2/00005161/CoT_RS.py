import cadquery as cq

# Define dimensions
base_diameter = 0.38527
base_height = 0.256849
upper_diameter = 0.256849
upper_height = 0.493151

# Create the first (base) cylinder
result = cq.Workplane("XY").circle(base_diameter / 2).extrude(base_height)

# Create the second cylinder, positioned on top of the first
result = result.faces("<Z").workplane(centerOption='CenterOfMass').circle(upper_diameter / 2).extrude(upper_height)

# Export to STL
result.val().exportStl("CoT_RS.stl")