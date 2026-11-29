import cadquery as cq
length = 0.75
width = 0.375
height = 0.015611
hole_diameter = 0.09375
padding = 0.015625
# Create the base rectangle and extrude
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)
# Calculate hole center position relative to the center of the rectangle on XY
hole_x = (length / 2) - padding
hole_y = (width / 2) - padding
# Switch to the top face and position hole correctly with respect to rectangle geometry
result = (
    result.faces('>Z')
    .workplane(origin=(0,0,height))
    .center(hole_x, hole_y)
    .hole(hole_diameter)
)
result.val().exportStl("MCTS_with_Const.stl")
