import cadquery as cq

# First trapezoid parameters
base1 = 1.11043

top1 = 0.55953
height1 = 0.625913
width1 = 1.0011

# Second trapezoid parameters
base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835

# Make first trapezoidal prism
# Sketch base on XY, centered at (0,0)
# The trapezoid will be symmetric along X
x1 = base1 / 2
x2 = top1 / 2
y0 = 0
y1 = height1

trapezoid1 = (
    cq.Workplane("XY")
    .polyline([
        (-x1, y0),
        (x1, y0),
        (x2, y1),
        (-x2, y1),
        (-x1, y0)
    ])
    .close()
    .extrude(width1)
)

# Second trapezoidal prism (slightly larger, much less thick)
x1_2 = base2 / 2
x2_2 = top2 / 2
y0_2 = 0
y1_2 = height2

trapezoid2 = (
    cq.Workplane("XY")
    .polyline([
        (-x1_2, y0_2),
        (x1_2, y0_2),
        (x2_2, y1_2),
        (-x2_2, y1_2),
        (-x1_2, y0_2)
    ])
    .close()
    .extrude(width2)
)

# Attach the second trapezoid to the 'top' side of the first trapezoid
# We'll align the bottom face of the second trapezoid to the top face of the first trapezoid
# and center them along X

# The first trapezoid is extruded along Z from z=0 to z=width1
# Place the second so its base aligns with the top face (z=width1)

# Optionally, rotate the second trapezoid if needed for a 'right' attachment
# Here, we rotate it 90 degrees about X to stand it up on its side, and then move it

# Let's assume we want the second trapezoid to stand on the 'right' side face of the first (i.e., at x=+base1/2)

# So we rotate about Y axis by 90 degrees and move it to the right
trapezoid2_aligned = (
    trapezoid2
    .rotate((0,0,0),(0,1,0),90)
    .translate((x1, height1/2, width1/2 - width2/2))
)

# Combine the two
assembly = trapezoid1.union(trapezoid2_aligned)

# Export as STL
assembly.val().exportStl("ToT.stl")