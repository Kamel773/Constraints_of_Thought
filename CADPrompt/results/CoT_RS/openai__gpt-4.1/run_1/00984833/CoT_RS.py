import cadquery as cq

# Dimensions
length = 0.475652
width_base = 0.049547
width_top = 0.198188
height = 0.317101

# Create the base rectangle and extrude
base = (
    cq.Workplane("XY")
    .rect(length, width_base)
    .extrude(height)
)

# Create the top, narrower rectangle and extrude, positioned on top of the base
# Center it on XY, then move up by the height of the base

top = (
    cq.Workplane("XY")
    .rect(length, width_top)
    .extrude(height)
    .translate((0, 0, height))
)

# Combine the two solids
result = base.union(top)

# Export as STL
result.val().exportStl("CoT_RS.stl")