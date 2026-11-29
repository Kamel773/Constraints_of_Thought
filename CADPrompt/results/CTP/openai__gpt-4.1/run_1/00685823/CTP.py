import cadquery as cq

length = 0.668421
width = 0.334211
height = 0.668421
circle_diameter = 0.2625
circle_radius = circle_diameter / 2

# Create a rectangle
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
    .faces('>Z')  # Select top face
    .workplane(centerOption='CenterOfMass')  # Corrected capitalization
    .center(0, 0)
    .circle(circle_radius)
    .cutThruAll()
)

# Export to STL
result.val().exportStl('CTP.stl')