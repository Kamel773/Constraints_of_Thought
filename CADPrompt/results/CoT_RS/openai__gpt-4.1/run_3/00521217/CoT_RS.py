import cadquery as cq

# Dimensions
diam_large = 0.059646
height_large = 0.750036
diam_small = diam_large / 2  # 0.029823
height_small = height_large * 5  # 3.75018

# Create the large cylinder
large_cyl = cq.Workplane("XY").circle(diam_large / 2).extrude(height_large)

# Create the small, longer cylinder on the bottom of the first one
# The bottom face is at z=0, so we can workplane(offset=-height_small)
small_cyl = (
    large_cyl
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .circle(diam_small / 2)
    .extrude(-height_small)
)

# Export as STL
small_cyl.val().exportStl("CoT_RS.stl")