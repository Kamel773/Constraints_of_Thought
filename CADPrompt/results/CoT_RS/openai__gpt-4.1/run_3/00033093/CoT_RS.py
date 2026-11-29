import cadquery as cq

# Plate dimensions
length = 1.16102
width = 0.0729
height = 1.5

# Hole parameters
dia = 0.072899
radius = dia / 2

# Hole positions (relative to bottom-left corner of top face)
left_hole_x = 0.252909
right_hole_x = length - 0.127776
hole_y = width / 2  # center of width
top_edge_y = width
hole_from_top = 0.595655
# Since the origin is at bottom left, calculate Y position from bottom:
hole_y_pos = top_edge_y - hole_from_top

# Create the base plate
plate = (
    cq.Workplane("XY")
      .box(length, width, height)
)

# Cut the two holes
result = (
    plate
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([
        (left_hole_x - length/2, hole_y_pos - width/2),
        (right_hole_x - length/2, hole_y_pos - width/2)
    ])
    .hole(dia)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")