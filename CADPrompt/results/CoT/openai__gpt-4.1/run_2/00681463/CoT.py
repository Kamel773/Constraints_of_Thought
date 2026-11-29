import cadquery as cq

# Step 1: Create a rectangular box with given dimensions
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.001  # Fillet radius must be less than half the smallest box dimension

# Create the box
result = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Step 2: Fillet the edges along the length (the long edges)
# Fillet radius must be less than half of width or height
# Here, width is extremely small, so the fillet radius must be much smaller
result = (
    result.edges("|X")
    .fillet(fillet_radius)
)

# Step 3: Export as STL
result.val().exportStl("CoT.stl")
