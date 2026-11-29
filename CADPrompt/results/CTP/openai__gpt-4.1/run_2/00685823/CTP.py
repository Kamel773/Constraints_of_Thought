import cadquery as cq

length = 0.668421
width = 0.334211
height = 0.668421
diameter = 0.2625
radius = diameter / 2

# Start a workplane, create a rectangle, extrude it, then drill holes at the vertices
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
    .faces('>Z')
    .workplane()
    .vertices()
    .hole(diameter)
)

# Save the result as STL
result.val().exportStl('CTP.stl')