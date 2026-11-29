import cadquery as cq

# Step 1: Define base length and extrusion depth
base_length = 0.676776
extrusion_depth = 0.75

# Step 2: Specify the positions along the base (x-axis) for each key point
x0 = 0.0
x1 = x0 + 0.20312
x2 = x1 + 0.066535
x3 = x2 + 0.20312
x4 = x3 + 0.066534
x5 = base_length

# Step 3: Assign the y-coordinates for each key profile point
# Points: left base, first peak, first trough, center peak, second trough, third peak, right base
# y0: left base, y1: first peak, y2: first trough, y3: center peak, y4: second trough, y5: third peak, y6: right base
# The right base x is base_length, y is 0
profile_points = [
    (x0, 0.0),           # left base
    (x1, 0.102138),      # first peak
    (x2, 0.059507),      # first trough
    (x3, 0.135891),      # center peak
    (x4, 0.05773),       # second trough
    (x5, 0.089704),      # third peak
    (base_length, 0.0)   # right base
]

# Step 4 & 5: Construct the 2D profile polyline and close it
mountain_profile = (
    cq.Workplane("XY")
    .polyline(profile_points)
    .close()
)

# Step 6: Extrude the closed profile along z-axis
mountain_solid = mountain_profile.extrude(extrusion_depth)

# Step 7: Translate the 3D object along x-axis
mountain_solid = mountain_solid.translate((-0.349931, 0, 0))

# Export as STL
mountain_solid.val().exportStl("Const.stl")