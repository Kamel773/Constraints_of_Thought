import cadquery as cq

# Parameters
gap = 0.015  # Thickness of the rack walls
base = 0.037173
height = 0.759401
thickness = 0.015931

# Outer right-angled triangle (vertices at (0,0), (base,0), (0,height))
outer = [
    (0, 0),
    (base, 0),
    (0, height),
    (0, 0)
]

# Inner triangle, offset inwards by 'gap' along both axes
# Let's offset manually for a right triangle: inner vertices at (gap, gap), (base-gap, gap), (gap, height-gap)
inner = [
    (gap, gap),
    (base-gap, gap),
    (gap, height-gap),
    (gap, gap)
]

# Create the sketch
result = (
    cq.Workplane('XY')
    .polyline(outer)
    .close()
    .polyline(inner[::-1])  # reverse to ensure hollow region is correct
    .close()
    .extrude(thickness)
)

result.val().exportStl("CoT.stl")