import cadquery as cq

# Step 1: Create the rectangular prism (base solid)
length = 1.5
width = 0.52105
height = 0.15789
base = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))

# Step 2: Define the semi-circular profile for the cutout
diameter = (length / 2) + 2 * 0.067116  # ≈ 1.701232
radius = diameter / 2

# Step 3: Position the semi-circular profile: 
# The flat edge should be aligned with the center of one long face (let's use the positive X face, center in Y, at Z=0)
# The semi-circle will be sketched on the YZ plane, with its flat edge on the XZ (i.e., flat at X = length/2), and extruded along the X axis

# For a proper semi-circle, use a circle and trim or a polyline arc
# We'll draw a half-circle (180 deg arc) from (0, -radius) to (0, radius) centered at (0,0)

semi_circle_cut = (
    cq.Workplane("YZ")
    .workplane(origin=(length/2, 0, height/2))
    .moveTo(0, -radius)
    .threePointArc((radius, 0), (0, radius))
    .lineTo(0, -radius)  # Close back to start
    .close()
    .extrude(-width, both=True)
)

# Step 5: Subtract the extruded semi-circular solid from the box
result = base.cut(semi_circle_cut)

# Export as STL
result.val().exportStl("Const.stl")