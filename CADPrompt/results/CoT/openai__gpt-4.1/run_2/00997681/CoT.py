import cadquery as cq

# Dimensions
length = 0.058594  # x-axis (long edge)
width = 0.75      # y-axis (short edge)
height = 0.216797 # z-axis

# Fillet radius: difference between height and 0.1875 units
fillet_radius = height - 0.1875  # = 0.029297

# Start with a rectangle in the XY plane, extrude first
rect = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# Select edges along min X (x = -length/2)
result = (
    rect
    .edges("<X")    # Select only edges at minimum X
    .fillet(fillet_radius)
)

# Save as STL
result.val().exportStl("CoT.stl")
