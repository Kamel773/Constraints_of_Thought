import cadquery as cq

length = 1.16102
width = 0.0729
height = 1.5
hole_diameter = 0.072899
left_offset = 0.252909
right_offset = 0.127776
top_offset = 0.595655

# Create base plate
result = cq.Workplane("XY").rect(length, width).extrude(height)

# Calculate hole centers based on the top face (XY plane, Z = height)
left_hole_x = -length/2 + left_offset
right_hole_x = length/2 - right_offset
hole_y = width/2 - top_offset

# Cut holes from the top face
result = (
    result.faces("<Z")
    .workplane()
    .pushPoints([(left_hole_x, hole_y), (right_hole_x, hole_y)])
    .hole(hole_diameter)
)

result.val().exportStl("MCTS_with_CoT.stl")