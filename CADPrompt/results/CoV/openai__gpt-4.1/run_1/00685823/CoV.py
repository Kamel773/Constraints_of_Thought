import cadquery as cq

# Constants for dimensions
rect_length = 0.668421
rect_width = 0.334211
hole_diameter = 0.2625
extrude_height = rect_length
hole_radius = hole_diameter / 2
move_x = rect_length / 2
move_y = rect_width / 2

# Make the solid, then cut the hole through center
result = (
    cq.Workplane('XY')
    .rect(rect_length, rect_width)
    .extrude(extrude_height)
    .faces('>Z')
    .workplane()
    .moveTo(move_x, move_y)
    .circle(hole_radius)
    .cutBlind(-extrude_height)
)

# Export as STL
result.val().exportStl('CoV.stl')