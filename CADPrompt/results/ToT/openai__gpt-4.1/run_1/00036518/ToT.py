import cadquery as cq

# Parameters
diameter = 0.375
height = 0.691189
top_chord = 0.208765
radius = diameter / 2.0

# 1. Create the full cylinder
cyl = cq.Workplane("XY").circle(radius).extrude(height)

# 2. Define the cutting plane as a wedge-shaped solid
# Cutting plane: at base x = -radius, up to top x = -radius + top_chord, angled down to x = +radius at base
# We'll make a large block/wedge to cut with

# Points for the cutting tool profile (side view, YZ plane)
# At Z=0: x = -radius (start)
# At Z=height: x = -radius + top_chord (end)
# At Z=0: x = +radius (close wedge)

pts = [
    (-radius, 0),                 # Base, left side
    (-radius + top_chord, height),# Top, shifted right
    (radius+1, height),           # Top, far right (extend to fully intersect)
    (radius+1, 0),                # Base, far right
]

# Extrude this profile along Y to cover the cylinder
cutter = (
    cq.Workplane("XZ")
    .polyline(pts)
    .close()
    .extrude(2*radius+2, both=True, combine=False)
)

# 3. Cut the cylinder with the wedge
sliced = cyl.cut(cutter)

# 4. Orient object (optional, rotate for proper orientation)
# For example, rotate so sliced face is up (about X axis)
# (Can adjust or remove this as needed)
sliced = sliced.rotate((0,0,0), (1,0,0), 90)

# 5. Export to STL
sliced.val().exportStl("ToT.stl")