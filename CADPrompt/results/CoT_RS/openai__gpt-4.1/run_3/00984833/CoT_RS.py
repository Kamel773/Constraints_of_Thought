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

# Create the top rectangle and extrude, then move to sit on top of the base
# Centered at same X and Y, so just translate in Z

top = (
    cq.Workplane("XY")
    .rect(length, width_top)
    .extrude(height)
    .translate((0, 0, height))
)

# Combine both solids
result = base.union(top)

# Export to STL
result.val().exportStl("CoT_RS.stl")