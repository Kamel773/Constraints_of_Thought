import cadquery as cq

# Parameters for first trapezoidal prism (main body)
base1 = 1.11043
base2 = 0.55953
height1 = 0.625913
width1 = 1.0011

# Parameters for second trapezoidal prism (attached part)
base1_b = 1.27908
base2_b = 0.619642
height2 = 0.75
width2 = 0.201835

# Create the first right trapezoidal prism (lying in XY, extruded along Z)
# Draw trapezoid centered at origin for easier alignment
p1 = [(-base1/2, 0), (base1/2, 0), (base2/2, height1), (-base2/2, height1)]
trapezoid1 = (
    cq.Workplane("XY")
    .polyline(p1)
    .close()
    .extrude(width1)
)

# Create the second right trapezoidal prism (attached part)
p2 = [(-base1_b/2, 0), (base1_b/2, 0), (base2_b/2, height2), (-base2_b/2, height2)]
trapezoid2 = (
    cq.Workplane("XY")
    .polyline(p2)
    .close()
    .extrude(width2)
)

# Position the second trapezoid on the right face of the first prism
# The right face of the first prism is at Z = width1
# We'll align the bottom left corner of trapezoid2 with the bottom right corner of trapezoid1
# Since both are centered on X, the rightmost X of trapezoid1 is base1/2 at y=0, z=0
# Place the lower left corner of trapezoid2 at that position, flush with Z=width1 (end of extrusion)

# Compute translation for alignment
# Let's attach the second prism to the +Z face of the first, so shift along Z by width1
# To align the bases: shift along X by (base1/2 - base1_b/2)
# To align along Y: keep at y=0
# We'll also rotate the second prism so its width extrusion matches the main prism's width direction
# (So rotate 90 deg around X to extrude along Y or Z if needed. But here we keep both extruded along Z.)

# If you want the second prism to be 'on top' and flush, you may want to put it flush with the +Z face
trapezoid2 = trapezoid2.translate(((base1-base1_b)/2, 0, width1 - width2))

# Combine the two solids
result = trapezoid1.union(trapezoid2)

# Export as STL
result.val().exportStl("ToT.stl")