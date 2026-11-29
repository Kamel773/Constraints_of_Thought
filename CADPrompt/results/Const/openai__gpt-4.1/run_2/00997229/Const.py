import cadquery as cq

# Parameters (units arbitrary, as per input)
length = 0.848067
width = 0.197368
thickness = 0.04  # Choose a reasonable thickness for a wrench

# Circle diameters
circle1_dia = 0.157782  # smaller, left
circle2_dia = 0.196626  # larger, right

# Hole diameters
hole_dia = 0.094737

# Calculate rectangle corners (centered on origin for symmetry)
rect_x0 = -length/2
rect_x1 = length/2
rect_y0 = -width/2
rect_y1 = width/2

# Centers for the end circles
circle1_center = (rect_x0, 0)
circle2_center = (rect_x1, 0)

# Start a sketch
sketch = (
    cq.Workplane("XY")
    # Draw rectangle handle
    .rect(length, width)
    # Add left circle
    .workplane(offset=0)
    .center(rect_x0, 0)
    .circle(circle1_dia/2)
    # Add right circle
    .workplane(offset=0)
    .center(rect_x1 - rect_x0, 0)  # Move relative to last center
    .circle(circle2_dia/2)
)

# To union the rectangle and both circles, we can use the 'combine' parameter in extrude,
# but to have a single closed profile, we instead use 'add' in a single Workplane:
profile = (
    cq.Workplane("XY")
    .rect(length, width)
    .center(rect_x0, 0)
    .circle(circle1_dia/2)
    .center(length, 0)
    .circle(circle2_dia/2)
)

# Extrude the profile
wrench = profile.extrude(thickness)

# Cut holes at centers of the two ends
wrench = (
    wrench
    .faces("<Z")  # bottom face
    .workplane(centerOption="CenterOfMass")
    .center(rect_x0, 0)
    .hole(hole_dia)
    .center(length, 0)
    .hole(hole_dia)
)

# Export the result
wrench.val().exportStl("Const.stl")