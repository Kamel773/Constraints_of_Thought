import cadquery as cq

# Dimensions
block_length = 0.448905
block_width = 0.75
block_height = 0.136861
hole_length = 0.328467
hole_width = 0.229927
hole_separation = 0.104015
hole_corner_radius = 0.025

# Offsets for two holes
x1 = -(hole_separation / 2)
x2 = +(hole_separation / 2)

# Create block
result = (
    cq.Workplane('XY')
    .rect(block_length, block_width)
    .extrude(block_height)
)
# Make holes with filleted corners
for x in [x1, x2]:
    # Create a rectangle with filleted corners as a separate wire/profile
    hole_profile = (
        cq.Sketch()
        .rect(hole_length, hole_width)
        .vertices().fillet(hole_corner_radius)
    )
    # Position profile and cut
    result = (
        result
        .faces('>Z').workplane(centerOption="CenterOfMass").center(x, 0)
        .placeSketch(hole_profile)
        .cutThruAll()
    )

# Export STL
result.val().exportStl('CTP.stl')