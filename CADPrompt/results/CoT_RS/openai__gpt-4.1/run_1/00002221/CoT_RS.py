import cadquery as cq

# Dimensions
length = 0.75      # Long side of rectangle
width = 0.0625     # Short side of rectangle
height = 0.0034    # Thickness (extrusion height)

# First rectangle (lies flat in XY plane, like a floor)
floor = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Second rectangle (stands up in YZ plane, like a wall)
# Move origin to the right edge of the floor, then rotate up
wall = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    .translate((0, (width/2)-(width/2), height/2))  # Centered on origin, raise to align bottom with XY
    .rotate((0,0,0), (0,1,0), 90)                  # Rotate up 90 deg about Y axis
    .translate((length/2, 0, height/2))            # Move to right edge of the floor
)

# The wall needs to connect along its long edge (length) to the corresponding edge of the floor
# The translation ensures the bottom edge of the wall sits flush atop the floor's right edge

# Combine the two parts
result = floor.union(wall)

# Export as STL
result.val().exportStl("CoT_RS.stl")
