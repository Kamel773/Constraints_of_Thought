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

# Create the top rectangle, centered, and extrude above the base
# We move the top rectangle up by the height of the base to sit on top

top = (
    cq.Workplane("XY")
    .rect(length, width_top)
    .extrude(height)
    .translate((0, 0, height))
)

# Combine the base and top parts
result = base.union(top)

# Export to STL
result.val().exportStl("CoT.stl")
