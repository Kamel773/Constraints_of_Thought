import cadquery as cq

# Dimensions
length = 0.475652
width_base = 0.049547
width_top = 0.198188
height = 0.317101

# Create the base tier
base = (
    cq.Workplane('XY')
    .rect(length, width_base)
    .extrude(height)
)

# Create the top tier, centered on the base and placed on top
upper = (
    cq.Workplane('XY')
    .rect(length, width_top)
    .extrude(height)
    .translate((0, 0, height))
)

# Combine both tiers
result = base.union(upper)

# Export the result as STL
result.val().exportStl('ToT.stl')