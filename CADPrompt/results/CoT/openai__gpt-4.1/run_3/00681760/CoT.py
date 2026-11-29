import cadquery as cq

# Rectangle parameters
rect_length = 0.525
rect_width = 0.75
rect_height = 0.1125

# Trapezium parameters
trap_long_base = rect_length         # 0.525
trap_short_base = 0.3
trap_height = rect_height            # 0.1125
extrude_depth = rect_width           # 0.75

# Create the base rectangle block
base = cq.Workplane('XY').box(rect_length, rect_width, rect_height, centered=(True, True, False))

# Create the trapezium profile
# We'll sketch the trapezium in the XZ plane
# Place the trapezium so its shorter base sits flush on the top face of the rectangle, attached along one long edge

# The rectangle top face is at Z = rect_height
# Its long edge runs along the X axis, centered at Y = 0, Z = rect_height
# We will attach the smaller base of the trapezium to the rectangle's long edge at Y = -rect_width/2, Z = rect_height

# Calculate X coordinates for the trapezium (so it's centered over the rectangle)
x0 = -trap_long_base/2
x1 = trap_long_base/2
x2 = -trap_short_base/2
x3 = trap_short_base/2

# Y coordinate: the trapezium will be extruded in +Y, so profile is at Y = -rect_width/2
trap_y = -rect_width/2

# Z coordinates:
z0 = rect_height          # bottom (attached to rectangle top surface)
z1 = rect_height + trap_height  # top of trapezium

# Trapezium points (drawn counter-clockwise)
trap_pts = [
    (x2, z0),   # left of short base
    (x3, z0),   # right of short base
    (x1, z1),   # right of long base
    (x0, z1)    # left of long base
]

# Create the trapezium as a face, then extrude it along Y
trapezium = (
    cq.Workplane('XZ', origin=(0, trap_y, 0))
      .polyline(trap_pts)
      .close()
      .extrude(extrude_depth, both=False)
)

# Combine the base and the trapezium
result = base.union(trapezium)

# Export the result as STL
result.val().exportStl("CoT.stl")