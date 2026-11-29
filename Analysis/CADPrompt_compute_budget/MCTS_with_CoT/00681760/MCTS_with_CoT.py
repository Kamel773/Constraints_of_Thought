import cadquery as cq

# Dimensions
length = 0.525
width = 0.75
height = 0.1125
trapezium_long_base = length
trapezium_short_base = 0.3
trapezium_height = height

# Create the base rectangular block, centered at origin
base = cq.Workplane('XY').box(length, width, height)

# Find Y positions for the long and short bases of the trapezium
# We'll attach the SMALLER base to the positive X face (long edge at X = +length/2)
# Trapezium is sketched in the YZ plane at X = +length/2

# The longer base (0.525) is at Y: -length/2 to +length/2 (so fills the base fully)
# The short base (0.3) is centered on the same Y center, so Y: -0.15 to +0.15

# For trapezium profile in YZ plane at X=+length/2:
trapezium_profile = (
    cq.Workplane('YZ')
    .workplane(origin=(length/2, 0, height/2))
    .polyline([
        (-trapezium_short_base/2, 0),   # Bottom left (small base, Z=0)
        (trapezium_short_base/2, 0),    # Bottom right
        (trapezium_long_base/2, trapezium_height),   # Top right (long base, Z=height)
        (-trapezium_long_base/2, trapezium_height),  # Top left
        (-trapezium_short_base/2, 0)   # Close
    ])
    .close()
)

# Extrude the trapezium along -X (negative X), so that the extrusion goes backward from the rectangle's face
# Extrude by width, centered about Y=0
trapezium_solid = trapezium_profile.extrude(-width)

# The base is centered at origin, and trapezium is attached to +length/2 face, so their alignment is correct
# Combine both solids
result = base.union(trapezium_solid)

result.val().exportStl("MCTS_with_CoT.stl")