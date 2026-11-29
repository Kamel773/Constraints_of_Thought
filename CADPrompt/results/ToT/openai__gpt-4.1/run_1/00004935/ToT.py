import cadquery as cq

# Dimensions
base_diameter = 1.5
base_height = 0.114796
top_diameter = 1.17857
top_height = 0.306123

doc = cq.Workplane("XY")
# Base cylinder
base = doc.circle(base_diameter/2).extrude(base_height)
# Top cylinder, translated by base height
combined = base.union(
    doc.circle(top_diameter/2).extrude(top_height).translate((0, 0, base_height))
)
# Export
combined.val().exportStl("ToT.stl")