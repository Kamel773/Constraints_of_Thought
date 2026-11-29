import cadquery as cq

# Dimensions
length = 0.475652
width_bottom = 0.049547
width_top = 0.198188
height = 0.317101

# Create the bottom tier (wider rectangle)
base = (
    cq.Workplane('XY')
    .rect(length, width_bottom)
    .extrude(height)
)

# Create the top tier (narrower rectangle), positioned on top of the bottom tier
upper = (
    cq.Workplane('XY')
    .rect(length, width_top)
    .extrude(height)
    .translate((0, 0, height))
)

# Combine both tiers
result = base.union(upper)

# Export as STL
result.val().exportStl('ToT.stl')