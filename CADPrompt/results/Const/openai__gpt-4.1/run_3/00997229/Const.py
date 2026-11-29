import cadquery as cq

# Parameters
length = 0.848067          # Rectangle length (wrench handle)
width = 0.197368           # Rectangle width (wrench handle)

diam_small = 0.157782      # Diameter of smaller circle (one end)
diam_large = 0.196626      # Diameter of larger circle (other end)
hole_diam = 0.094737       # Diameter of both holes
thickness = 0.025          # Chosen thickness for wrench body (positive, arbitrary for 3D)

# Derived positions
half_length = length / 2
half_width = width / 2

# Centers of circles (along X axis)
center1 = (-half_length, 0)      # Left end (smaller circle)
center2 = (half_length, 0)       # Right end (larger circle)

# 1. Start sketching on the XY plane
wrench_profile = (
    cq.Workplane("XY")
    # Add smaller circle at left end
    .center(center1[0], center1[1]).circle(diam_small / 2)
    # Add larger circle at right end
    .center(center2[0] - center1[0], center2[1] - center1[1]).circle(diam_large / 2)
    # Return to origin and add rectangle handle
    .center(-center2[0], 0).rect(length, width)
    # Union profile (combine all wires)
    .consolidateWires()
)

# 2. Extrude profile
wrench = wrench_profile.extrude(thickness)

# 3. Cut hole in smaller circle end
wrench = wrench.faces("<Z").workplane(centerOption="CenterOfMass").center(center1[0], center1[1]).hole(hole_diam, depth=thickness)

# 4. Cut hole in larger circle end
wrench = wrench.faces("<Z").workplane(centerOption="CenterOfMass").center(center2[0], center2[1]).hole(hole_diam, depth=thickness)

# Export as STL
wrench.val().exportStl("Const.stl")